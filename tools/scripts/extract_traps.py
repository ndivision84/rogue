#!/usr/bin/env python3
"""
extract_traps.py — Таблица ловушек Rogue 5.4.4 из extern.c (tr_name[]) +
эффекты из move.c (be_trapped()), с перекрёстной проверкой по 5.4.5j.

Использование:
    python3 extract_traps.py <extern.c 544> <extern.c 545j> <выход.md>
"""
import re
import sys
from pathlib import Path

RE_TR_544 = re.compile(r'^\s*"([^"]+)",?\s*$')
RE_TR_545J = re.compile(
    r'^\s*JSTR_STATIC\(\s*"[^"]*"\s*,\s*"([^"]+)"\s*\)\s*,?\s*$'
)

# Константы в порядке индексов tr_name[] (см. rogue.h: T_DOOR=0 … T_MYST=7).
CONSTS = ["T_DOOR", "T_ARROW", "T_SLEEP", "T_BEAR", "T_TELEP", "T_DART", "T_RUST", "T_MYST"]

# Эффекты ловушек — вручную выверены по switch (tr) в be_trapped() (move.c).
EFFECTS = {
    "a trapdoor":            "Падение на следующий уровень (level++, new_level()); «you fell into a trap!»",
    "an arrow trap":         "Стрела: swing(s_lvl-1, s_arm, 1); при попадании roll(1,6) урона; иначе стрела падает на пол: «an arrow shoots past you»",
    "a sleeping gas trap":   "Сон: no_command += SLEEPTIME; «a strange white mist envelops you and you fall asleep»",
    "a beartrap":            "Обездвиживает на BEARTIME ходов: «you are caught in a bear trap»",
    "a teleport trap":       "Телепортирует на случайное место уровня (teleport())",
    "a poison dart trap":    "Дротик: swing(s_lvl+1, s_arm, 1); при попадании roll(1,4) урона + Str-1 (если нет R_SUSTSTR и не save(VS_POISON)); «a small dart just hit you in the shoulder»",
    "a rust trap":           "Ржавчина: rust_armor(cur_armor); «a gush of water hits you on the head»",
    "a mysterious trap":     "Случайный эффект rnd(11) — от «parallel dimension» до «you pack turns <color>!»",
}


def extract_block(content: str, marker: str = "tr_name[") -> str:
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
        m = RE_TR_544.match(line)
        if m:
            out.append(m.group(1))
    return out


def parse_545j(block: str):
    out = []
    for line in block.splitlines():
        m = RE_TR_545J.match(line)
        if m:
            out.append(m.group(1))
    return out


def render(names):
    lines = []
    lines.append("# Ловушки (Traps) — Rogue 5.4.4\n")
    lines.append("| # | Константа | tr_name | Эффект |")
    lines.append("|---|---|---|---|")
    for i, name in enumerate(names):
        const = CONSTS[i] if i < len(CONSTS) else "?"
        effect = EFFECTS.get(name, "?")
        lines.append(f"| {i} | `{const}` | {name} | {effect} |")
    lines.append("")
    lines.append("## Обозначения\n")
    lines.append("- **#** — индекс в массиве `tr_name[]` и константа `T_*` (см. `rogue.h`).")
    lines.append("- **tr_name** — английское название ловушки (5.4.4).")
    lines.append("- **Эффект** — по коду `switch (tr)` в `be_trapped()` (`move.c`); в кавычках — оригинальные сообщения.")
    lines.append("")
    lines.append("## Примечания\n")
    lines.append("- `NTRAPS = 8`, `MAXTRAPS = 10`, `TRAP = '^'` (символ ловушки на карте).")
    lines.append("- В 5.4.5j добавлены не влияющие на перевод изменения: проверка `JROGUE_MAX_DUNGEON_LEVEL`")
    lines.append("  для `T_DOOR`, `jrogue_add_turns` (защита от переполнения) для `T_BEAR`/`T_SLEEP`,")
    lines.append("  `jec_draw_terrain_at` для `T_TELEP`, NULL-проверка для `arrow`.")
    lines.append("- Английские строки в 5.4.5j обёрнуты в `JSTR(\"...\", \"english\")` и совпадают с 5.4.4 дословно.")
    lines.append("")
    return "\n".join(lines)


def main():
    if len(sys.argv) != 4:
        print(__doc__)
        sys.exit(1)

    ext544 = Path(sys.argv[1])
    ext545j = Path(sys.argv[2])
    out_file = Path(sys.argv[3])

    t544 = ext544.read_text(encoding="utf-8", errors="replace")
    t545j = ext545j.read_text(encoding="utf-8", errors="replace")

    n544 = parse_544(extract_block(t544))
    n545j = parse_545j(extract_block(t545j))

    print(f"5.4.4:  tr_name={len(n544)}")
    print(f"5.4.5j: tr_name={len(n545j)}")

    if len(n544) != len(n545j):
        print("\n! Разное число записей — проверьте парсинг.")
        sys.exit(1)

    mismatches = 0
    for i, (a, b) in enumerate(zip(n544, n545j)):
        if a != b:
            mismatches += 1
            print(f"  ! #{i}: 544=\"{a}\" vs 545j=\"{b}\"")

    if mismatches == 0:
        print(f"\nOK: все {len(n544)} записей совпали между 5.4.4 и 5.4.5j.")

    out_file.parent.mkdir(parents=True, exist_ok=True)
    out_file.write_text(render(n544), encoding="utf-8")
    print(f"\nЗаписано: {out_file}")


if __name__ == "__main__":
    main()
