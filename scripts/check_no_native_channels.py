#!/usr/bin/env python3
"""Reject the retired native ``channels:`` field in this org template."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Iterator, Sequence

import yaml


ROOT = Path(__file__).resolve().parents[1]


def iter_retired_fields(
    node: object,
    path: tuple[str, ...] = (),
    *,
    allow_category_routing_key: bool = False,
) -> Iterator[str]:
    if isinstance(node, dict):
        for raw_key, value in node.items():
            key = str(raw_key)
            child_path = (*path, key)
            if key == "channels" and not allow_category_routing_key:
                yield ".".join(child_path)
            yield from iter_retired_fields(
                value,
                child_path,
                allow_category_routing_key=key == "category_routing",
            )
    elif isinstance(node, list):
        for index, value in enumerate(node):
            yield from iter_retired_fields(value, (*path, f"[{index}]"))


def scan(path: Path) -> list[str]:
    try:
        document = yaml.safe_load(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, yaml.YAMLError):
        return [f"{path.name}:yaml_parse_error"]
    return [f"{path.name}:{field}:retired_native_channels" for field in iter_retired_fields(document)]


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--file", type=Path, default=ROOT / "org.yaml")
    args = parser.parse_args(argv)
    findings = scan(args.file.resolve())
    if findings:
        print("Native-channel tombstone check failed:", file=sys.stderr)
        for finding in findings:
            print(f"  {finding}", file=sys.stderr)
        return 1
    print("Native-channel tombstone check passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
