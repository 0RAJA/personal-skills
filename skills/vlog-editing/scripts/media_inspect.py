#!/usr/bin/env python3
"""本地音视频清单。需要支持 fd 协议的 FFmpeg 和 ffprobe，预览另需 Pillow。"""
import argparse
import io
import json
import math
import subprocess
import sys
from pathlib import Path

FIELDS = (
    "format=format_name,duration:"
    "stream=index,codec_type,codec_name,start_time,duration,width,height,pix_fmt,nb_frames,"
    "sample_aspect_ratio,display_aspect_ratio,avg_frame_rate,r_frame_rate,color_range,color_space,color_transfer,"
    "color_primaries,sample_rate,channels,channel_layout,sample_fmt:"
    "stream_disposition=attached_pic:stream_tags=rotate:stream_side_data=rotation"
)


def run(path, program, before, after):
    # 通过可寻址的标准输入读取单个文件，禁止解复用器打开网络或其他路径。
    cmd = [program, "-v", "error", *before, "-protocol_whitelist", "fd",
           "-fd", "0", "-i", "fd:", *after]
    with path.open("rb") as source:
        result = subprocess.run(cmd, stdin=source, capture_output=True)
    if result.returncode:
        message = result.stderr.decode(errors="replace").strip().splitlines()
        raise ValueError(program + ": " + (message[-1][:240] if message else "失败"))
    return result.stdout


def probe(path):
    if not path.is_file():
        raise ValueError("需要本地普通文件")
    data = json.loads(run(path, "ffprobe", [], ["-show_entries", FIELDS, "-of", "json"]))
    streams = []
    for stream in data.get("streams", []):
        if stream.get("codec_type") not in ("video", "audio"):
            continue
        if stream.pop("disposition", {}).get("attached_pic"):
            continue
        tags = stream.pop("tags", {})
        side = stream.pop("side_data_list", [])
        if stream["codec_type"] == "video":
            stream["rotation"] = next((s["rotation"] for s in side if "rotation" in s),
                                      tags.get("rotate", 0))
            hint = {"arib-std-b67": "HLG", "smpte2084": "PQ"}.get(stream.get("color_transfer"))
            if hint:
                stream["transfer_hint"] = hint
        else:
            stream.pop("avg_frame_rate", None)
            stream.pop("r_frame_rate", None)
        streams.append(stream)
    if not streams:
        raise ValueError("未发现音视频流")
    return {"format": data.get("format", {}), "streams": streams}


def decode(path, streams):
    maps = [arg for s in streams for arg in ("-map", f"0:{s['index']}")]
    run(path, "ffmpeg", ["-nostdin", "-xerror"],
        [*maps, "-abort_on", "empty_output_stream", "-f", "null", "-"])


def sample_times(value):
    try:
        times = [float(t) for t in value.split(",")]
    except ValueError:
        times = []
    if not 1 <= len(times) <= 100 or any(t < 0 or not math.isfinite(t) for t in times):
        raise argparse.ArgumentTypeError("请给出 1 到 100 个用逗号分开的非负有限秒数")
    return times


def sheet(path, asset, output, count, at=None):
    video = next((s for s in asset["streams"] if s["codec_type"] == "video"), None)
    if video is None:
        if at is not None:
            raise ValueError("指定取样点需要视频流")
        return {"status": "SKIP", "reason": "无视频流"}
    from PIL import Image, ImageDraw

    duration = float(video.get("duration") or asset["format"].get("duration") or 0)
    if at is not None:
        if duration > 0 and max(at) >= duration:
            raise ValueError("取样点超出视频时长")
        times = at
    else:
        if duration <= 0 or asset["format"].get("format_name", "").endswith("_pipe"):
            count = 1
        if int(video.get("nb_frames", 0)) > 0:
            count = min(count, int(video["nb_frames"]))
        times = [round(duration * i / count, 6) for i in range(count)] if count > 1 else [0.0]
    count = len(times)
    cols = min(4, count)
    # 定点复看时让竖片占满更多空间，均匀取样保持原有网格尺寸。
    ratio = video["width"] / video["height"]
    sar = video.get("sample_aspect_ratio", "1:1")
    if sar not in ("N/A", "1:1", "0:1"):
        w, h = map(int, sar.split(":"))
        if w and h:
            ratio *= w / h
    if int(video["rotation"]) % 180 == 90:
        ratio = 1 / ratio
    height = 400 if at is not None and ratio < 1 else 180
    grid = Image.new("RGB", (320 * cols, (height + 24) * math.ceil(count / cols)), "#171717")
    draw = ImageDraw.Draw(grid)
    for i, t in enumerate(times):
        seek = ["-ss", str(t)] if t else []
        frame = run(path, "ffmpeg", ["-nostdin", *seek],
                    ["-map", f"0:{video['index']}", "-frames:v", "1",
                     "-vf", f"scale=320:{height}:force_original_aspect_ratio=decrease",
                     "-f", "image2pipe", "-c:v", "png", "-"])
        if not frame:
            raise ValueError(f"{t:g}s 未取得画面")
        with Image.open(io.BytesIO(frame)) as img:
            x, y = i % cols * 320, i // cols * (height + 24)
            size = (max(1, min(320, round(height * ratio))), max(1, min(height, round(320 / ratio))))
            if size != img.size:
                img = img.resize(size)
            grid.paste(img, (x + (320 - img.width) // 2, y + (height - img.height) // 2))
            draw.text((x + 8, y + height + 3), f"#{i + 1}  requested {t:.3f}s", fill="white")
    with output.open("xb") as target:
        grid.save(target, format="JPEG", quality=90)
    return {"file": str(output), "stream": video["index"], "requested_seconds": times}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="+", type=Path)
    parser.add_argument("--decode", action="store_true", help="完整解码所有音视频流，跳过封面")
    parser.add_argument("--sheet", type=Path, help="新目录，首视频流预览，时间为请求采样点，非精确帧时间")
    sampling = parser.add_mutually_exclusive_group()
    sampling.add_argument("--at", type=sample_times, help="指定单个视频取样秒数，以逗号分隔，配合 --sheet 使用")
    sampling.add_argument("--count", type=int, default=8, help="每个视频的最大采样数，默认 8")
    args = parser.parse_args()
    if args.at is not None and (not args.sheet or len(args.files) != 1):
        parser.error("--at 需要 --sheet 和一个视频文件")
    if not 1 <= args.count <= 100:
        parser.error("--count 应在 1 到 100 之间")
    if args.sheet:
        try:
            args.sheet.mkdir()
        except OSError as exc:
            parser.error(str(exc))

    assets = []
    failed = False
    for i, path in enumerate(args.files, 1):
        asset = {"input": i, "file": path.name}
        assets.append(asset)
        try:
            asset.update(probe(path))
        except (OSError, ValueError) as exc:
            asset["error"] = str(exc)
            failed = True
            continue
        if args.decode:
            try:
                decode(path, asset["streams"])
                asset["decode"] = "PASS"
            except (OSError, ValueError) as exc:
                asset["decode_error"] = str(exc)
                failed = True
        if args.sheet:
            try:
                asset["sheet"] = sheet(path, asset, args.sheet / f"{i:04}.jpg", args.count, args.at)
            except (ImportError, OSError, ValueError) as exc:
                asset["sheet_error"] = str(exc)
                failed = True
    print(json.dumps(assets, indent=2, ensure_ascii=False))
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
