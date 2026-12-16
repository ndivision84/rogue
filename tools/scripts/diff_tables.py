#!/usr/bin/env python3
"""
diff_tables.py — Попарное сравнение таблиц 5.4.4 и 5.4.5j.

Использование:
    python3 diff_tables.py <каталог_544> <каталог_545j> <каталог_диффов>

Пример:
    python3 diff_tables.py extracts/544 extracts/545j diffs/tables
"""
import difflib
import re
import sys
from pathlib import Path


def normalize(text: str) -> str:
    """Убирает const и нормализует пробелы/табуляции для смыслового сравнения."""
    lines = []
    for line in text.splitlines():
        line = re.sub(r"\bconst\b", "", line)
        line = re.sub(r"[ \t]+", " ", line).strip()
        lines.append(line)
    return "\n".join(lines)


def main():
    if len(sys.argv) != 4:
        print(__doc__)
        sys.exit(1)
    d544 = Path(sys.argv[1])
    d545j = Path(sys.argv[2])
    out = Path(sys.argv[3])
    out.mkdir(parents=True, exist_ok=True)

    names = sorted(
        {p.stem for p in d544.glob("*.txt")}
        | {p.stem for p in d545j.glob("*.txt")}
    )
    print(f"Сравниваем таблиц: {len(names)}\n")

    identical_raw = 0
    differ_raw = 0
    identical_norm = 0
    differ_norm = 0

    for name in names:
        f544 = d544 / f"{name}.txt"
        f545j = d545j / f"{name}.txt"
        t544 = f544.read_text(encoding="utf-8") if f544.exists() else ""
        t545j = f545j.read_text(encoding="utf-8") if f545j.exists() else ""

        raw_diff = list(difflib.unified_diff(
            t544.splitlines(), t545j.splitlines(),
            fromfile=f"544/{name}.txt", tofile=f"545j/{name}.txt",
            lineterm="",
        ))
        raw_file = out / f"{name}.raw.diff"
        if raw_diff:
            raw_file.write_text("\n".join(raw_diff) + "\n", encoding="utf-8")
            differ_raw += 1
            raw_status = f"DIFFERS ({len(raw_diff)} строк)"
        else:
            if raw_file.exists():
                raw_file.unlink()
            identical_raw += 1
            raw_status = "IDENTICAL"

        norm_diff = list(difflib.unified_diff(
            normalize(t544).splitlines(), normalize(t545j).splitlines(),
            fromfile=f"544/{name}.norm", tofile=f"545j/{name}.norm",
            lineterm="",
        ))
        norm_file = out / f"{name}.norm.diff"
        if norm_diff:
            norm_file.write_text("\n".join(norm_diff) + "\n", encoding="utf-8")
            differ_norm += 1
            norm_status = f"DIFFERS ({len(norm_diff)} строк)"
        else:
            if norm_file.exists():
                norm_file.unlink()
            identical_norm += 1
            norm_status = "IDENTICAL"

        print(f"{name:14s}  raw: {raw_status:30s}  norm: {norm_status}")

    print(f"\nraw:  identical={identical_raw}  differs={differ_raw}")
    print(f"norm: identical={identical_norm}  differs={differ_norm}")
    print(f"\nДиффы: {out}")


if __name__ == "__main__":
    main()
