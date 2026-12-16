#!/usr/bin/env python3
"""
extract_weapons.py — Таблица оружия Rogue 5.4.4 из extern.c и weapons.c,
с перекрёстной проверкой по 5.4.5j.

Использование:
    python3 extract_weapons.py <extern.c 544> <weapons.c 544> \
        <extern.c 545j> <weapons.c 545j> <выход.md>
"""
import re
import sys
from pathlib import Path

RE_WEAP_544 = re.compile(
    r'^\{\s*"([^"]+)",\s*(\d+),\s*(\d+),\s*NULL,\s*(?:TRUE|FALSE)\s*\},?.*$'
)
RE_WEAP_545J = re.compile(
    r'^\{\s*JSTR_STATIC\("([^"]+)",\s*"([^"]+)"\),\s*(\d+),\s*(\d+),\s*NULL,\s*(?:TRUE|FALSE)\s*\},?.*$'
)
RE_INIT = re.compile(
    r'^\{\s*"([^"]+)",\s*"([^"]+)",\s*(NO_WEAPON|BOW|\d+),\s*([^,]+),\s*\},?(?:\s*/\*.*\*/)?\s*$'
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


def parse_weap_info_544(block: str):
    out = []
    for line in block.splitlines():
        m = RE_WEAP_544.match(line.strip())
        if m:
            out.append({"name": m.group(1), "prob": m.group(2), "worth": m.group(3)})
    return out


def parse_weap_info_545j(block: str):
    out = []
    for line in block.splitlines():
        m = RE_WEAP_545J.match(line.strip())
        if m:
            out.append({"name": m.group(2), "prob": m.group(3), "worth": m.group(4)})
    return out


def parse_init_dam(block: str):
    out = []
    for line in block.splitlines():
        m = RE_INIT.match(line.strip())
        if m:
            out.append({
                "dam": m.group(1), "hrl": m.group(2),
                "launch": m.group(3).strip(), "flags": m.group(4).strip(),
            })
    return out


def flags_display(flags: str) -> str:
    if flags == "0":
        return "—"
    return flags.replace("|", ", ")


def launch_display(launch: str) -> str:
    if launch == "NO_WEAPON":
        return "—"
    return launch


def render(items):
    lines = []
    lines.append("# Оружие (Weapons) — Rogue 5.4.4\n")
    lines.append("| Имя | Prob | Worth | Урон (рукопашная) | Урон (бросок) | Launch | Флаги |")
    lines.append("|---|---|---|---|---|---|---|")
    for it in items:
        lines.append(
            f"| {it['name']} | {it['prob']} | {it['worth']} "
            f"| {it['dam']} | {it['hrl']} | {launch_display(it['launch'])} | {flags_display(it['flags'])} |"
        )
    lines.append("")
    lines.append("## Обозначения\n")
    lines.append("- **Prob** — вес при генерации предмета.")
    lines.append("- **Worth** — стоимость в золоте.")
    lines.append("- **Урон** — в формате `NxM` (число кубиков × грань).")
    lines.append("- **Launch** — `BOW` (запускается из лука), `—` (не запускается).")
    lines.append("- **ISMANY** — предмет появляется группой.")
    lines.append("- **ISMISL** — метательное оружие (можно бросить).")
    lines.append("- **0x0** — нет урона (лук в рукопашную).")
    lines.append("")
    lines.append("## Примечание\n")
    lines.append("- У `dagger` в оригинале флаг указан дважды: `ISMISL|ISMISL` — сохранено как есть.")
    lines.append("")
    return "\n".join(lines)


def main():
    if len(sys.argv) != 6:
        print(__doc__)
        sys.exit(1)

    ext544 = Path(sys.argv[1])
    wep544 = Path(sys.argv[2])
    ext545j = Path(sys.argv[3])
    wep545j = Path(sys.argv[4])
    out_file = Path(sys.argv[5])

    w544 = parse_weap_info_544(extract_block(ext544.read_text(encoding="utf-8", errors="replace"), "weap_info["))
    w545j = parse_weap_info_545j(extract_block(ext545j.read_text(encoding="utf-8", errors="replace"), "weap_info["))
    d544 = parse_init_dam(extract_block(wep544.read_text(encoding="utf-8", errors="replace"), "init_dam["))
    d545j = parse_init_dam(extract_block(wep545j.read_text(encoding="utf-8", errors="replace"), "init_dam["))

    print(f"5.4.4:  weap_info={len(w544)}, init_dam={len(d544)}")
    print(f"5.4.5j: weap_info={len(w545j)}, init_dam={len(d545j)}")

    if not (len(w544) == len(d544) == len(w545j) == len(d545j)):
        print("\n! Разное число записей — проверьте парсинг.")
        sys.exit(1)

    items = []
    mismatches = 0
    for i in range(len(w544)):
        a, b, c, d = w544[i], d544[i], w545j[i], d545j[i]
        items.append({
            "name": a["name"], "prob": a["prob"], "worth": a["worth"],
            "dam": b["dam"], "hrl": b["hrl"],
            "launch": b["launch"], "flags": b["flags"],
        })
        diffs = []
        if a["name"] != c["name"]: diffs.append("name")
        if a["prob"] != c["prob"]: diffs.append("prob")
        if a["worth"] != c["worth"]: diffs.append("worth")
        if b["dam"] != d["dam"]: diffs.append("dam")
        if b["hrl"] != d["hrl"]: diffs.append("hrl")
        if b["launch"] != d["launch"]: diffs.append("launch")
        if b["flags"] != d["flags"]: diffs.append("flags")
        if diffs:
            mismatches += 1
            print(f"  ! {a['name']}: расхождения: {', '.join(diffs)}")

    if mismatches == 0:
        print(f"\nOK: все {len(items)} записей совпали между 5.4.4 и 5.4.5j.")

    out_file.parent.mkdir(parents=True, exist_ok=True)
    out_file.write_text(render(items), encoding="utf-8")
    print(f"\nЗаписано: {out_file}")


if __name__ == "__main__":
    main()
