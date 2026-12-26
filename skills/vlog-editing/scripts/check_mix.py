#!/usr/bin/env python3
"""逐段核对零点对齐的整轨 WAV 与单音轨导出视频。仅检验混音转录，不能判断原混音与画面是否同步或替代试听。"""
import argparse
import json
import math
import subprocess
from contextlib import contextmanager
from pathlib import Path

import numpy as np
from scipy.signal import correlate

RATE = 8000
BLOCK = RATE // 2
INPUT = ["-protocol_whitelist", "fd", "-fd", "0", "-i", "fd:"]


@contextmanager
def pcm(path, reference):
    if not path.is_file():
        raise ValueError("需要本地普通文件")
    with path.open("rb") as source:
        info = json.loads(subprocess.check_output([
            "ffprobe", "-v", "error", *INPUT, "-show_entries",
            "format=format_name:stream=codec_type,start_time,channels", "-of", "json"
        ], stdin=source))
        streams = info.get("streams", [])
        video = [s for s in streams if s["codec_type"] == "video"]
        audio = [s for s in streams if s["codec_type"] == "audio"]
        if len(audio) != 1 or audio[0].get("channels") not in (1, 2):
            raise ValueError("仅支持一条单声道或立体声音轨")
        if reference:
            if info["format"]["format_name"] != "wav":
                raise ValueError("参考文件须为整轨 WAV")
            origin = 0
        else:
            if len(video) != 1 or "start_time" not in video[0] or "start_time" not in audio[0]:
                raise ValueError("导出须有单一视频流及明确的音画起点")
            origin = float(video[0]["start_time"])
        source.seek(0)
        # 保留时间戳，据视频首帧补齐或裁去前导音频，避免分别归零掩盖错位。
        cmd = ["ffmpeg", "-v", "error", "-nostdin", "-xerror", "-copyts", *INPUT,
               "-map", "0:a:0", "-af", f"asetpts=PTS-({origin})/TB,aresample={RATE}:async=1:first_pts=0",
               "-ac", "2", "-f", "f32le", "-"]
        with subprocess.Popen(cmd, stdin=source, stdout=subprocess.PIPE) as proc:
            yield proc.stdout
        if proc.returncode:
            raise ValueError("解码失败")


def read(stream):
    data = np.frombuffer(stream.read(BLOCK * 8), "<f4").reshape(-1, 2).astype(float)
    if not np.isfinite(data).all():
        raise ValueError("音频含非有限值")
    return data


def match(x, y):
    # 在前后各半秒中寻找峰值，双声道能量归一化，把显著的增益变化也计入差异。
    energy = np.r_[0., np.cumsum((y*y).sum(axis=1))]
    dot = sum(correlate(a, b, mode="valid", method="fft") for a, b in zip(y.T, x.T))
    scores = 2*dot / ((x*x).sum() + energy[len(x):] - energy[:-len(x)] + 1e-15)
    best = int(scores.argmax())
    score = float(scores[best])
    scores[max(0, best-RATE//100):best+RATE//100+1] = -1
    return (best-BLOCK)*1000/RATE, round(score, 4), scores.max() >= score-.03


def check(ref, out, tolerance):
    last = np.zeros((BLOCK, 2))
    now = read(out)
    actual = len(now)
    offset = passed = quiet = failed = uncertain = 0
    examples = []
    max_delay = 0.
    while len(x := read(ref)):
        following = read(out)
        actual += len(following)
        y = np.concatenate((last, now, following))
        y = np.pad(y, ((0, 3*BLOCK-len(y)), (0, 0)))
        last, now = y[BLOCK:2*BLOCK], following
        detail = {"at_s": offset/RATE}
        offset += len(x)
        if np.mean(x*x) < 1e-10:
            edge = math.ceil(tolerance*RATE/1000)
            interior = last[edge:max(edge, len(x)-edge)]
            if not interior.size or np.mean(interior**2) < 1e-8:
                quiet += 1
                continue
            detail["reason"] = "静音段出现额外声音"
            failed += 1
        else:
            delay, score, ambiguous = match(x, y)
            detail.update(delay_ms=delay, similarity=score)
            if score < .8:
                detail["reason"] = "波形不符，延时估计不可靠"
                failed += 1
            elif ambiguous:
                detail["reason"] = "存在多个相近峰值"
                uncertain += 1
            elif abs(delay) > tolerance:
                detail["reason"] = "延时超限，正值为导出偏晚"
                failed += 1
            else:
                passed += 1
                max_delay = max(max_delay, abs(delay))
                continue
        if len(examples) < 10:
            examples.append(detail)
    while len(extra := read(out)):
        actual += len(extra)
    # AAC 尾帧常有不足一帧的填充。
    if abs(actual-offset) > max(tolerance, 25)*RATE/1000:
        failed += 1
        examples.append({"reason": "音轨长度不符"})
    return dict(export_seconds=actual/RATE, matched=passed, silent=quiet, failed=failed, ambiguous=uncertain,
                max_matched_abs_delay_ms=max_delay, examples=examples, reference_seconds=offset/RATE)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reference", type=Path)
    parser.add_argument("export", type=Path)
    parser.add_argument("--tolerance-ms", type=float, default=40)
    args = parser.parse_args()
    if not 0 <= args.tolerance_ms <= 200:
        parser.error("容差范围为 0 至 200 ms")
    try:
        with pcm(args.reference, True) as ref, pcm(args.export, False) as out:
            result = check(ref, out, args.tolerance_ms)
        status = "FAIL" if result["failed"] else "BLOCKED" if result["ambiguous"] or not result["matched"] else "PASS"
        print(json.dumps(dict(status=status, tolerance_ms=args.tolerance_ms, **result), ensure_ascii=False))
        return {"PASS": 0, "FAIL": 1, "BLOCKED": 2}[status]
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        print(json.dumps(dict(status="BLOCKED", reason=str(exc)), ensure_ascii=False))
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
