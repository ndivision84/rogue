#!/usr/bin/env python3
"""
extract_options.py — Таблица опций Rogue 5.4.4 из options.c (optlist[]),
с перекрёстной проверкой по 5.4.5j (добавленные опции).

Использование:
    python3 extract_options.py <options.c 544> <options.c 545j> <выход.md>
"""
import re
import sys
from pathlib import Path

RE_ENTRY_544 = re.compile(
    r'\{\s*"([^"]+)"\s*,\s*"([^"]+)"\s*,\s*&?([A-Za-z0-9_]+)\s*,\s*(\w+)\s*,\s*(\w+)\s*\}'
)
RE_ENTRY_545J = re.compile(
    r'\{\s*"([^"]+)"\s*,\s*JSTR_STATIC\(\s*"[^"]*"\s*,\s*"([^"]+)"\s*\)\s*,\s*&?([A-Za-z0-9_]+)\s*,\s*(\w+)\s*,\s*(\w+)\s*\}'
)

TYPE_MAP = {
    "get_bool": "bool",
    "get_sf":   "bool (special)",
    "get_str":  "string",
    "get_inv_t": "inventory style",
    "get_num":  "number",
    "get_lang": "language",
}

DEFAULTS_544 = {
    "terse":     "noterse",
    "flush":     "noflush",
    "jump":      "nojump",
    "seefloor":  "seefloor",
    "passgo":    "nopassgo",
    "tombstone": "tombstone",
    "inven":     "overwrite",
    "name":      "account name",
    "fruit":     "slime-mold",
    "file":      "~/rogue.save",
}

DEFAULTS_545J_NEW = {
    "color":    "color",
    "cursor":   "nocursor",
    "language": "auto",
}


def extract_block(content: str, marker: str = "optlist[]") -> str:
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


def flatten(s: str) -> str:
    return re.sub(r'\s+', ' ', s)


def parse_544(block: str):
    flat = flatten(block)
    out = []
    for m in RE_ENTRY_544.finditer(flat):
        out.append({
            "name": m.group(1),
            "prompt": m.group(2),
            "var": m.group(3),
            "putfunc": m.group(4),
            "getfunc": m.group(5),
        })
    return out


def parse_545j(block: str):
    flat = flatten(block)
    out = []
    for m in RE_ENTRY_545J.finditer(flat):
        out.append({
            "name": m.group(1),
            "prompt": m.group(2),
            "var": m.group(3),
            "putfunc": m.group(4),
            "getfunc": m.group(5),
        })
    return out


def type_str(getfunc: str) -> str:
    return TYPE_MAP.get(getfunc, getfunc)


def render(opts_544, opts_545j):
    lines = []
    lines.append("# Опции (Options) — Rogue 5.4.4\n")
    lines.append("| Опция | Тип | По умолчанию | Prompt |")
    lines.append("|---|---|---|---|")
    for o in opts_544:
        default = DEFAULTS_544.get(o["name"], "?")
        lines.append(
            f"| {o['name']} | {type_str(o['getfunc'])} | {default} | {o['prompt']} |"
        )
    lines.append("")
    lines.append("## Обозначения\n")
    lines.append("- **Тип** — по имени `get-функции` в `optlist[]`: `bool` (get_bool/get_sf),")
    lines.append("  `string` (get_str), `inventory style` (get_inv_t).")
    lines.append("- **По умолчанию** — из `extern.c` (5.4.4) и оригинального руководства.")
    lines.append("- **Prompt** — приглашение из `optlist[]`.")
    lines.append("")

    names_544 = {o["name"] for o in opts_544}
    added = [o for o in opts_545j if o["name"] not in names_544]
    if added:
        lines.append("## Опции, добавленные в 5.4.5j\n")
        lines.append("| Опция | Тип | По умолчанию | Prompt |")
        lines.append("|---|---|---|---|")
        for o in added:
            default = DEFAULTS_545J_NEW.get(o["name"], "?")
            lines.append(
                f"| {o['name']} | {type_str(o['getfunc'])} | {default} | {o['prompt']} |"
            )
        lines.append("")
        lines.append("Эти опции **отсутствуют в 5.4.4** и добавлены в 5.4.5j (leopard-gecko/rogue_5.4.5_jec):")
        lines.append("- `color` — цветной режим (jec-рендер).")
        lines.append("- `cursor` — показывать курсор во время игры.")
        lines.append("- `language` — язык интерфейса (`en`/`ja`/`auto`).")
        lines.append("")

    lines.append("## Примечания\n")
    lines.append("- `inven` в `extern.c` (5.4.4) инициализирован как `INV_OVER` (`0`),")
    lines.append("  но в `main.c` (строка ~267) переопределяется на `INV_CLEAR` при поддержке терминала —")
    lines.append("  поэтому оригинальное руководство указывает `[overwrite]`.")
    lines.append("- `file` в 5.4.4 по умолчанию `~/rogue.save`; в 5.4.5j — `rogue.save` (без `~/`).")
    lines.append("- `name`, `fruit`, `file` — строковые опции; в `optlist[]` их переменные (`whoami`, `fruit`, `file_name`)")
    lines.append("  передаются **без `&`** (это массивы `char[]`, а не `char*`), что отражено в скрипте.")
    lines.append("")
    return "\n".join(lines)


def main():
    if len(sys.argv) != 4:
        print(__doc__)
        sys.exit(1)

    opt544 = Path(sys.argv[1])
    opt545j = Path(sys.argv[2])
    out_file = Path(sys.argv[3])

    t544 = opt544.read_text(encoding="utf-8", errors="replace")
    t545j = opt545j.read_text(encoding="utf-8", errors="replace")

    o544 = parse_544(extract_block(t544))
    o545j = parse_545j(extract_block(t545j))

    print(f"5.4.4:  optlist={len(o544)}")
    print(f"5.4.5j: optlist={len(o545j)}")

    names_544 = {o["name"] for o in o544}
    names_545j = {o["name"] for o in o545j}
    added = sorted(names_545j - names_544)
    removed = sorted(names_544 - names_545j)

    if added:
        print(f"\nДобавлено в 5.4.5j ({len(added)}): {', '.join(added)}")
    if removed:
        print(f"Удалено в 5.4.5j ({len(removed)}): {', '.join(removed)}")

    # Сверка общих опций по getfunc (тип)
    common = names_544 & names_545j
    mismatches = 0
    for name in common:
        a = next(o for o in o544 if o["name"] == name)
        b = next(o for o in o545j if o["name"] == name)
        if a["getfunc"] != b["getfunc"]:
            mismatches += 1
            print(f"  ! {name}: getfunc 544={a['getfunc']} vs 545j={b['getfunc']}")

    if mismatches == 0 and not removed:
        print(f"\nOK: все общие {len(common)} опций совпали по типу между 5.4.4 и 5.4.5j.")

    out_file.parent.mkdir(parents=True, exist_ok=True)
    out_file.write_text(render(o544, o545j), encoding="utf-8")
    print(f"\nЗаписано: {out_file}")


if __name__ == "__main__":
    main()
