#!/usr/bin/env python3
"""
inspect_changes.py — Показывает:
  1. Дифф struct monster и struct obj_info между 5.4.4 и 5.4.5j.
  2. Первые строки ключевых .norm.diff таблиц.

Использование:
    python3 inspect_changes.py <путь_к_rogue.h_544> <путь_к_rogue.h_545j>
"""
import difflib
import re
import sys
from pathlib import Path

STRUCTS = ["monster", "obj_info"]
DIFF_DIR = Path("/Users/abayrak/Downloads/roguework/diffs/tables")
TABLES = ["monsters", "arm_info", "pot_info", "ring_info",
          "scr_info", "weap_info", "ws_info",
          "things", "inv_t_name", "tr_name", "helpstr"]
HEAD = 50


def extract_struct(content: str, name: str) -> str:
    lines = content.splitlines()
    pattern = r"^struct\s+" + re.escape(name) + r"\s*\{"
    result = []
    in_block = False
    for line in lines:
        if not in_block:
            if re.search(pattern, line):
                in_block = True
                result.append(line)
                if "};" in line:
                    break
        else:
            result.append(line)
            if "};" in line:
                break
    return "\n".join(result)


def show_structs(h544: Path, h545j: Path) -> None:
    t544 = h544.read_text(encoding="utf-8", errors="replace")
    t545j = h545j.read_text(encoding="utf-8", errors="replace")
    for name in STRUCTS:
        s544 = extract_struct(t544, name)
        s545j = extract_struct(t545j, name)
        print("=" * 72)
        print("struct " + name + ": 5.4.4 = " + str(len(s544.splitlines()))
              + " строк, 5.4.5j = " + str(len(s545j.splitlines())) + " строк")
        print("=" * 72)
        diff = list(difflib.unified_diff(
            s544.splitlines(), s545j.splitlines(),
            fromfile="544/rogue.h", tofile="545j/rogue.h",
            lineterm=""))
        if diff:
            for line in diff:
                print(line)
        else:
            print("IDENTICAL")


def show_table_diffs() -> None:
    for name in TABLES:
        f = DIFF_DIR / (name + ".norm.diff")
        if not f.exists():
            print("\n=== " + name + ": файла нет ===")
            continue
        lines = f.read_text(encoding="utf-8").splitlines()
        n = min(HEAD, len(lines))
        print("\n=== " + name + ".norm.diff (первые " + str(n)
              + " из " + str(len(lines)) + " строк) ===")
        for line in lines[:n]:
            print(line)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print(__doc__)
        sys.exit(1)
    show_structs(Path(sys.argv[1]), Path(sys.argv[2]))
    show_table_diffs()
