#!/usr/bin/env python3
"""Validate the repository's minimal CITATION.cff release contract."""

from __future__ import annotations

import argparse
import re
import sys
from datetime import date
from pathlib import Path

import yaml

EXPECTED_VERSION = "v0.1.0"
EXPECTED_REPOSITORY = "https://github.com/ResistanceYX/idea-mortem"
EXPECTED_PUBLIC_SITE = "https://resistanceyx.github.io/idea-mortem/"
EXPECTED_LICENSE = "CC-BY-SA-4.0"


def validate_citation(root: Path) -> list[str]:
    """Return actionable local errors without contacting GitHub or inventing metadata."""
    file = root / "CITATION.cff"
    if not file.is_file():
        return ["缺少根目录 CITATION.cff；请先入库引用元数据，再创建对应 Release。"]
    try:
        data = yaml.safe_load(file.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, yaml.YAMLError) as exc:
        return [f"CITATION.cff 无法按 UTF-8 YAML 解析：{exc}"]
    if not isinstance(data, dict):
        return ["CITATION.cff 顶层必须是映射。"]

    errors = []
    expected_scalars = {
        "cff-version": "1.2.0",
        "type": "dataset",
        "repository-code": EXPECTED_REPOSITORY,
        "url": EXPECTED_PUBLIC_SITE,
        "license": EXPECTED_LICENSE,
        "version": EXPECTED_VERSION,
    }
    for field, expected in expected_scalars.items():
        if data.get(field) != expected:
            errors.append(f"CITATION.cff 的 `{field}` 必须为 `{expected}`。")
    if data.get("version") != EXPECTED_VERSION:
        errors.append(f"`version` 必须与本批 Release 标签 `{EXPECTED_VERSION}` 一致。")

    for field in ("message", "title", "abstract"):
        if not isinstance(data.get(field), str) or not data[field].strip():
            errors.append(f"CITATION.cff 的 `{field}` 必须是非空字符串。")

    authors = data.get("authors")
    if (
        not isinstance(authors, list)
        or not authors
        or not any(
            isinstance(author, dict) and author.get("name") == "ResistanceYX"
            for author in authors
        )
    ):
        errors.append("CITATION.cff 的 `authors` 必须包含 name: ResistanceYX。")

    keywords = data.get("keywords")
    if (
        not isinstance(keywords, list)
        or not keywords
        or any(not isinstance(keyword, str) or not keyword.strip() for keyword in keywords)
    ):
        errors.append("CITATION.cff 的 `keywords` 必须是非空字符串列表。")

    released = data.get("date-released")
    if isinstance(released, date):
        released_text = released.isoformat()
    elif isinstance(released, str):
        released_text = released
    else:
        released_text = ""
    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", released_text):
        errors.append("`date-released` 必须是 YYYY-MM-DD 形式的真实 ISO 日期。")
    else:
        try:
            date.fromisoformat(released_text)
        except ValueError:
            errors.append("`date-released` 不是真实存在的日历日期。")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="校验 IdeaMortem 的 CITATION.cff")
    parser.add_argument("--root", type=Path, default=Path.cwd(), help="仓库根目录，默认为当前目录")
    args = parser.parse_args()
    errors = validate_citation(args.root.resolve())
    if errors:
        for error in errors:
            print(f"错误：{error}", file=sys.stderr)
        return 1
    print("CITATION.cff 校验通过：版本、发布日期、作者、许可证与公开URL符合本批Release约定。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
