"""Read a single SiYuan Wiki binding. No MCP requests or filesystem writes."""

import argparse
import json
import re
import stat
import sys
from pathlib import Path


def unique_fields(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("配置含重复字段")
    return result


def parse(raw):
    data = json.loads(raw, object_pairs_hook=unique_fields)
    keys = ("notebookId", "homeId", "topicsId", "sourcesId")
    if not isinstance(data, dict):
        raise ValueError("配置必须是 JSON 对象")
    # Original workspace bindings had no version.
    version = data.setdefault("version", 1)
    if type(version) is not int or version != 1:
        raise ValueError("不支持的配置版本")
    if set(data) != {"version", "notebookName", *keys}:
        raise ValueError("字段缺失或包含未知字段")
    name = data["notebookName"]
    if not isinstance(name, str) or not name.strip() or name.startswith("<"):
        raise ValueError("笔记本名称无效")
    ids = [data[k] for k in keys]
    if not all(isinstance(i, str) and re.fullmatch(r"[0-9]{14}-[a-z0-9]{7}", i) for i in ids):
        raise ValueError("ID 格式无效")
    if len(set(ids)) != len(ids):
        raise ValueError("ID 重复")
    return data


def resolve(root, explicit=None):
    if explicit is not None:
        return "explicit", parse(explicit)
    if not root.is_absolute() or not root.is_dir():
        raise ValueError("请提供可访问的工作区根目录绝对路径")
    local = root / ".siyuan-wiki.json"
    try:
        mode = local.lstat().st_mode
    except FileNotFoundError:
        path = Path.home() / ".config/personal-skills/siyuan-wiki/config.json"
        if not stat.S_ISREG(path.lstat().st_mode):
            raise ValueError("用户配置必须是普通文件")
        return "user", parse(path.read_text(encoding="utf-8"))
    if not stat.S_ISREG(mode):
        raise ValueError("工作区配置必须是普通文件")
    return "workspace", parse(local.read_text(encoding="utf-8"))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("--stdin", action="store_true", help="use an explicit JSON binding")
    args = parser.parse_args()
    try:
        source, config = resolve(args.root, sys.stdin.read() if args.stdin else None)
    except (OSError, ValueError) as exc:
        sys.exit(f"无法解析 Wiki 绑定，停止操作：{exc}")
    print(json.dumps({"source": source, "config": config}, ensure_ascii=False))
