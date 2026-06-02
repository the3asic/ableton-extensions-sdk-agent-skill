#!/usr/bin/env python3
"""Extract a compact API index from an Ableton Extensions SDK .tgz or .d.ts file.

This does not understand all TypeScript. It is a grounding aid for agents: list
exports, declared classes/interfaces/types, and selected member signatures.
"""
from __future__ import annotations

import json
import re
import sys
import tarfile
from pathlib import Path


def read_source(path: Path) -> tuple[str, str]:
    if path.suffix == ".tgz":
        with tarfile.open(path) as tf:
            names = tf.getnames()
            type_name = next((n for n in names if n.endswith("dist/index.d.mts")), None)
            if type_name is None:
                type_name = next((n for n in names if n.endswith("dist/index.d.cts")), None)
            if type_name is None:
                raise SystemExit("No dist/index.d.mts or dist/index.d.cts found in tgz")
            text = tf.extractfile(type_name).read().decode("utf-8")  # type: ignore[union-attr]
            pkg_name = next((n for n in names if n.endswith("package.json")), None)
            label = str(path)
            if pkg_name:
                pkg = json.loads(tf.extractfile(pkg_name).read().decode("utf-8"))  # type: ignore[union-attr]
                label = f"{pkg.get('name', path.name)} {pkg.get('version', '')}".strip()
            return label, text
    return str(path), path.read_text(encoding="utf-8")


def block_for(text: str, kind: str, name: str) -> str:
    match = re.search(rf"^{re.escape(kind)}\s+{re.escape(name)}\b", text, re.M)
    if not match:
        return ""
    start = match.start()
    next_decl = re.search(
        r"^(declare class|interface|type|declare const|declare enum)\s+",
        text[start + 1 :],
        re.M,
    )
    end = start + 1 + next_decl.start() if next_decl else len(text)
    return text[start:end]


def signatures(block: str) -> list[str]:
    out: list[str] = []
    for raw in block.splitlines():
        line = raw.strip()
        if not line or line.startswith("/**") or line.startswith("*") or line in {"}", "};"}:
            continue
        if re.match(r"^(get |set |static |readonly |[A-Za-z_$][\w$?]+\(|[A-Za-z_$][\w$?]+:)", line):
            out.append(line.rstrip(";"))
    return out


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("usage: extract-sdk-api.py <ableton-extensions-sdk.tgz-or-index.d.mts>", file=sys.stderr)
        return 2
    label, text = read_source(Path(argv[1]))
    classes = re.findall(r"^declare class (\w+)", text, re.M)
    interfaces = re.findall(r"^interface (\w+)", text, re.M)
    types = re.findall(r"^type (\w+)", text, re.M)
    exports: list[str] = []
    for chunk in re.findall(r"^export \{([^}]+)\}", text, re.M):
        exports.extend(part.strip().split(" as ")[-1] for part in chunk.split(","))

    print("# Extracted Ableton Extensions SDK API index\n")
    print(f"Source: `{label}`\n")
    print(f"Declarations: {len(classes)} classes, {len(interfaces)} interfaces, {len(types)} types.\n")
    if exports:
        print("## Exports\n")
        print(", ".join(exports))
        print()
    print("## Classes\n")
    for cls in classes:
        print(f"### {cls}")
        block = block_for(text, "declare class", cls)
        sigs = signatures(block)[:40]
        if sigs:
            for sig in sigs:
                print(f"- `{sig}`")
        else:
            print("- _(no public signatures extracted)_")
        print()
    print("## Interfaces / types\n")
    for name in interfaces + types:
        print(f"- `{name}`")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
