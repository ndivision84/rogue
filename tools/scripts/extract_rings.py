#!/usr/bin/env python3
"""
extract_rings.py — Таблица колец Rogue 5.4.4 из extern.c (ring_info[]) и
rings.c (uses[] в ring_eat()), с перекрёстной проверкой по 5.4.5j.

Использование:
    python3 extract_rings.py <extern.c 544> <rings.c 544> \
        <extern.c 545j> <rings.c 545j> <выход.md>
"""
import re
import sys
from pathlib import Path

RE_RING_544 = re.compile(
    r'^\{\s*"([^"]+)",\s*(\d+),\s*(\d+),\s*NULL,\s*(?:TRUE|FALSE)\s*\},?.*$'
)
RE_RING_545J = re.compile(
    r'^\{\s*JSTR_STATIC\("([^"]+)",\s*"([^"]+)"\),\s*(\d+),\s*(\d+),\s*NULL,\s*(?:TRUE|FALSE)\s*\},?.*$'
)

# Эффекты колец — вручную выверены по rings.c (ring_on, ring_num, ring_eat)
# и упоминаниям ISWEARING(...) в остальных файлах.
EFFECTS = {
    "protection":          "Даёт бонус к AC (защите); в инвентаре отображается как [N].",
    "add strength":        "Повышает силу (Str) на величину бонуса кольца (o_arm).",
    "sustain strength":    "Предотвращает снижение силы (Str) — например, от яда.",
    "searching":           "Помогает при поиске ловушек и секретных дверей (R_SEARCH).",
    "see invisible":       "Позволяет видеть невидимых существ (invis_on).",
    "adornment":           "Кольцо-украшение, игрового эффекта нет (R_NOP).",
    "aggravate monster":   "Злит монстров на уровне (aggravate).",
    "dexterity":           "Увеличивает шанс попадания (R_ADDHIT); бонус [N].",
    "increase damage":     "Увеличивает урон (R_ADDDAM); бонус [N].",
    "regeneration":        "Ускоряет регенерацию здоровья (R_REGEN).",
    "slow digestion":      "Замедляет расход еды (R_DIGEST).",
    "teleportation":       "Вызывает случайную телепортацию (R_TELEPORT).",
    "stealth":             "Повышает скрытность (R_STEALTH).",
    "maintain armor":      "Защищает броню от ухудшения (R_SUSTARM).",
}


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


def parse_ring_info_544(block: str):
    out = []
    for line in block.splitlines():
        m = RE_RING_544.match(line.strip())
        if m:
            out.append({"name": m.group(1), "prob": m.group(2), "worth": m.group(3)})
    return out


def parse_ring_info_545j(block: str):
    out = []
    for line in block.splitlines():
        m = RE_RING_545J.match(line.strip())
        if m:
            out.append({"name": m.group(2), "prob": m.group(3), "worth": m.group(4)})
    return out


def parse_uses(block: str):
    vals = []
    for line in block.splitlines():
        for tok in re.findall(r'-?\d+', line):
            vals.append(int(tok))
    return vals


def render(items):
    lines = []
    lines.append("# Кольца (Rings) — Rogue 5.4.4\n")
    lines.append("| Имя | Prob | Worth | Расход еды | Эффект |")
    lines.append("|---|---|---|---|---|")
    for it in items:
        lines.append(
            f"| {it['name']} | {it['prob']} | {it['worth']} "
            f"| {it['use']} | {it['effect']} |"
        )
    lines.append("")
    lines.append("## Обозначения\n")
    lines.append("- **Prob** — вес при генерации предмета.")
    lines.append("- **Worth** — стоимость в золоте.")
    lines.append("- **Расход еды** — коэффициент из `uses[]` в `ring_eat()`:")
    lines.append("  положительный — дополнительный расход еды; отрицательный — вероятность (`rnd(|N|) == 0`);")
    lines.append("  для `slow digestion` знак инвертируется.")
    lines.append("- **Эффект** — по коду `rings.c` (`ring_on`, `ring_num`, `ring_eat`) и проверкам `ISWEARING(...)`.")
    lines.append("")
    return "\n".join(lines)


def main():
    if len(sys.argv) != 6:
        print(__doc__)
        sys.exit(1)

    ext544 = Path(sys.argv[1])
    rng544 = Path(sys.argv[2])
    ext545j = Path(sys.argv[3])
    rng545j = Path(sys.argv[4])
    out_file = Path(sys.argv[5])

    t_ext544 = ext544.read_text(encoding="utf-8", errors="replace")
    t_rng544 = rng544.read_text(encoding="utf-8", errors="replace")
    t_ext545j = ext545j.read_text(encoding="utf-8", errors="replace")
    t_rng545j = rng545j.read_text(encoding="utf-8", errors="replace")

    r544 = parse_ring_info_544(extract_block(t_ext544, "ring_info["))
    r545j = parse_ring_info_545j(extract_block(t_ext545j, "ring_info["))
    u544 = parse_uses(extract_block(t_rng544, "uses["))
    u545j = parse_uses(extract_block(t_rng545j, "uses["))

    print(f"5.4.4:  ring_info={len(r544)}, uses={len(u544)}")
    print(f"5.4.5j: ring_info={len(r545j)}, uses={len(u545j)}")

    if not (len(r544) == len(r545j) == len(u544) == len(u545j)):
        print("\n! Разное число записей — проверьте парсинг.")
        sys.exit(1)

    items = []
    mismatches = 0
    for i in range(len(r544)):
        name = r544[i]["name"]
        effect = EFFECTS.get(name, "?")
        items.append({
            "name": name,
            "prob": r544[i]["prob"],
            "worth": r544[i]["worth"],
            "use": u544[i],
            "effect": effect,
        })
        diffs = []
        if name != r545j[i]["name"]: diffs.append("name")
        if r544[i]["prob"] != r545j[i]["prob"]: diffs.append("prob")
        if r544[i]["worth"] != r545j[i]["worth"]: diffs.append("worth")
        if u544[i] != u545j[i]: diffs.append("uses")
        if diffs:
            mismatches += 1
            print(f"  ! {name}: расхождения: {', '.join(diffs)}")

    if mismatches == 0:
        print(f"\nOK: все {len(items)} записей совпали между 5.4.4 и 5.4.5j.")

    out_file.parent.mkdir(parents=True, exist_ok=True)
    out_file.write_text(render(items), encoding="utf-8")
    print(f"\nЗаписано: {out_file}")


if __name__ == "__main__":
    main()
