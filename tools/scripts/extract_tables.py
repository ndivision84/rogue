#!/usr/bin/env python3
"""
extract_tables.py — Выгрузка таблиц из extern.c для Rogue 5.4.4 / 5.4.5j.

Использование:
    python3 extract_tables.py <путь_к_extern.c> <каталог_вывода>

Пример:
    python3 extract_tables.py /Users/abayrak/Downloads/git/rogue544/extern.c \
        /Users/abayrak/Downloads/roguework/extracts/544
"""
import re
import sys
from pathlib import Path

TABLES = [
    "monsters",     # struct monster monsters[26]
    "a_class",      # int a_class[MAXARMORS]
    "things",       # struct obj_info things[NUMTHINGS]
    "arm_info",     # struct obj_info arm_info[MAXARMORS]
    "pot_info",     # struct obj_info pot_info[MAXPOTIONS]
    "ring_info",    # struct obj_info ring_info[MAXRINGS]
    "scr_info",     # struct obj_info scr_info[MAXSCROLLS]
    "weap_info",    # struct obj_info weap_info[MAXWEAPONS + 1]
    "ws_info",      # struct obj_info ws_info[MAXSTICKS]
    "e_levels",     # int e_levels[]
    "helpstr",      # struct h_list helpstr[]
    "inv_t_name",   # char *inv_t_name[]
    "tr_name",      # char *tr_name[]
]


def find_decl_line(line: str, name: str) -> bool:
    """Строка объявления таблицы: 'name[' и '=' на одной строке."""
    pattern = r"\b" + re.escape(name) + r"\s*\["
    return re.search(pattern, line) is not None and "=" in line


def ends_block(line: str) -> bool:
    """Строка завершает блок: содержит '};'."""
    return "};" in line


def extract_table(content: str, name: str) -> str:
    lines = content.splitlines()
    result = []
    in_block = False
    for line in lines:
        if not in_block:
            if find_decl_line(line, name):
                in_block = True
                result.append(line)
                if ends_block(line):
                    break
        else:
            result.append(line)
            if ends_block(line):
                break
    return "\n".join(result)


def process(src: Path, out_dir: Path) -> int:
    if not src.is_file():
        print(f"  ! Файл не найден: {src}")
        return 0
    content = src.read_text(encoding="utf-8", errors="replace")
    out_dir.mkdir(parents=True, exist_ok=True)

    ok = 0
    for name in TABLES:
        block = extract_table(content, name)
        out_file = out_dir / f"{name}.txt"
        if block:
            out_file.write_text(block + "\n", encoding="utf-8")
            n_lines = block.count("\n") + 1
            print(f"  OK   {name:14s}  {n_lines:4d} строк -> {out_file.name}")
            ok += 1
        else:
            if out_file.exists():
                out_file.unlink()
            print(f"  MISS {name}")
    return ok


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print(__doc__)
        sys.exit(1)
    src = Path(sys.argv[1])
    out = Path(sys.argv[2])
    print(f"Источник: {src}")
    print(f"Выход:    {out}\n")
    n = process(src, out)
    print(f"\nИзвлечено таблиц: {n}/{len(TABLES)}")
