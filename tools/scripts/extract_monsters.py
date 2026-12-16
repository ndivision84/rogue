#!/usr/bin/env python3
"""
extract_monsters.py — Строит таблицу монстров Rogue 5.4.4 из extern.c,
с перекрёстной проверкой по 5.4.5j.

Использование:
    python3 extract_monsters.py <extern.c 544> <extern.c 545j> <выход.md>
"""
import re
import sys
from pathlib import Path

RE_544 = re.compile(
    r'^\{\s*"([^"]+)",\s*(\d+),\s*([^,]+),\s*\{\s*([^,]+),\s*(\d+),\s*(\d+),\s*(-?\d+),\s*([^,]+),\s*"([^"]+)"\s*\}\s*\},?'
)
RE_545J = re.compile(
    r'^\{\s*JSTR_STATIC\("([^"]+)",\s*"([^"]+)"\),\s*(\d+),\s*([^,]+),\s*\{\s*([^,]+),\s*(\d+),\s*(\d+),\s*(-?\d+),\s*([^,]+),\s*"([^"]+)",\s*0\s*\}\s*\},?'
)


def extract_block(content: str, marker: str) -> str:
    lines = content.splitlines()
    result = []
    in_block = False
    for line in lines:
        if not in_block:
            if marker in line and "=" in line:
                in_block = True
                result.append(line)
                if "};" in line:
                    break
        else:
            result.append(line)
            if "};" in line:
                break
    return "\n".join(result)


def parse_544(block: str):
    out = []
    for line in block.splitlines():
        m = RE_544.match(line.strip())
        if m:
            out.append({
                "name": m.group(1),
                "carry": m.group(2),
                "flags": m.group(3).strip(),
                "str": m.group(4).strip(),
                "exp": m.group(5),
                "lvl": m.group(6),
                "arm": m.group(7),
                "hpt": m.group(8).strip(),
                "dmg": m.group(9),
            })
    return out


def parse_545j(block: str):
    out = []
    for line in block.splitlines():
        m = RE_545J.match(line.strip())
        if m:
            out.append({
                "name": m.group(2),
                "carry": m.group(3),
                "flags": m.group(4).strip(),
                "str": m.group(5).strip(),
                "exp": m.group(6),
                "lvl": m.group(7),
                "arm": m.group(8),
                "hpt": m.group(9).strip(),
                "dmg": m.group(10),
            })
    return out


def esc(s: str) -> str:
    return s.replace("|", "\\|")


def flags_display(flags: str) -> str:
    if flags == "0":
        return "—"
    return esc(flags.replace("|", ", ").strip())


def render(monsters):
    lines = []
    lines.append("# Монстры (Monsters) — Rogue 5.4.4\n")
    lines.append("| Буква | Имя | Carry | Флаги | Exp | Lvl | Arm | HP | Урон |")
    lines.append("|---|---|---|---|---|---|---|---|---|")
    for i, m in enumerate(monsters):
        letter = chr(ord("A") + i)
        lines.append(
            f"| {letter} | {m['name']} | {m['carry']} | {flags_display(m['flags'])} "
            f"| {m['exp']} | {m['lvl']} | {m['arm']} | {m['hpt']} | {m['dmg']} |"
        )
    lines.append("")
    lines.append("## Обозначения\n")
    lines.append("- `XX` — сила (Str) задаётся при генерации уровня.")
    lines.append("- `___` — здоровье (HP) задаётся при генерации уровня.")
    lines.append("- `0x0` — урон: «число кубиков × грань»; `0x0/0x0` — несколько атак.")
    lines.append("- `ISMEAN` — агрессивный (атакует первым).")
    lines.append("- `ISFLY` — летает.")
    lines.append("- `ISREGEN` — регенерирует здоровье.")
    lines.append("- `ISGREED` — жадный (стремится к золоту).")
    lines.append("- `ISINVIS` — невидим.")
    lines.append("- `—` — флагов нет.")
    lines.append("")
    return "\n".join(lines)


def main():
    if len(sys.argv) != 4:
        print(__doc__)
        sys.exit(1)
    f544 = Path(sys.argv[1])
    f545j = Path(sys.argv[2])
    out_file = Path(sys.argv[3])

    block544 = extract_block(f544.read_text(encoding="utf-8", errors="replace"), "monsters[")
    block545j = extract_block(f545j.read_text(encoding="utf-8", errors="replace"), "monsters[")

    m544 = parse_544(block544)
    m545j = parse_545j(block545j)

    print(f"5.4.4:  найдено монстров — {len(m544)}")
    print(f"5.4.5j: найдено монстров — {len(m545j)}")

    if len(m544) == len(m545j):
        mismatches = 0
        for i, (a, b) in enumerate(zip(m544, m545j)):
            diffs = []
            for k in ("name", "carry", "flags", "str", "exp", "lvl", "arm", "hpt", "dmg"):
                if a[k] != b[k]:
                    diffs.append(k)
            if diffs:
                mismatches += 1
                print(f"  ! {chr(ord('A') + i)}: расхождения: {', '.join(diffs)}")
        if mismatches == 0:
            print(f"\nOK: все {len(m544)} записей совпали между 5.4.4 и 5.4.5j.")
    else:
        print(f"\n! Разное число записей: 544={len(m544)}, 545j={len(m545j)}")

    out_file.parent.mkdir(parents=True, exist_ok=True)
    out_file.write_text(render(m544), encoding="utf-8")
    print(f"\nЗаписано: {out_file}")


if __name__ == "__main__":
    main()
