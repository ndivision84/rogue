#!/usr/bin/env python3
"""
extract_commands.py — Таблица команд Rogue 5.4.4 из extern.c (helpstr[]),
с перекрёстной проверкой по 5.4.5j.

Использование:
    python3 extract_commands.py <extern.c 544> <extern.c 545j> <выход.md>
"""
import re
import sys
from pathlib import Path

RE_544 = re.compile(
    r'^\{\s*(CTRL\(\'.\'\)|ESCAPE|\'(?:\\.|[^\'])\')\s*,\s*"([^"]*)"\s*,\s*(TRUE|FALSE)\s*\},?'
)
RE_545J = re.compile(
    r'^\{\s*(CTRL\(\'.\'\)|ESCAPE|\'(?:\\.|[^\'])\')\s*,\s*'
    r'JSTR_STATIC\(\s*"[^"]*"\s*,\s*"([^"]*)"\s*\)\s*,\s*(TRUE|FALSE)\s*\},?'
)


def extract_block(content: str, marker: str = "helpstr[]") -> str:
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


def norm_key(key: str) -> str:
    if key == "ESCAPE":
        return "ESC"
    if key.startswith("CTRL("):
        return "^" + key[6]
    inner = key[1:-1]
    if inner == r"\0":
        return "NUL"
    return inner


def parse_544(block: str):
    out = []
    for line in block.splitlines():
        m = RE_544.match(line.strip())
        if m:
            out.append({
                "key_raw": m.group(1),
                "key": norm_key(m.group(1)),
                "desc": m.group(2).strip(),
                "avail": m.group(3) == "TRUE",
            })
    return out


def parse_545j(block: str):
    out = []
    for line in block.splitlines():
        m = RE_545J.match(line.strip())
        if m:
            out.append({
                "key_raw": m.group(1),
                "key": norm_key(m.group(1)),
                "desc": m.group(2).strip(),
                "avail": m.group(3) == "TRUE",
            })
    return out


def render(cmds):
    lines = []
    lines.append("# Команды (Commands) — Rogue 5.4.4\n")
    lines.append("| Клавиша | Описание | Доступна с начала? |")
    lines.append("|---|---|---|")
    for c in cmds:
        avail = "Да" if c["avail"] else "Нет"
        lines.append(f"| `{c['key']}` | {c['desc']} | {avail} |")
    lines.append("")
    lines.append("## Обозначения\n")
    lines.append("- **Клавиша** — нормализованное имя: `^H` = Ctrl-H, `ESC` = Escape, `NUL` = специальные строки-легенды.")
    lines.append("- **Описание** — из `helpstr[]` (5.4.4), с обрезанным ведущим табом.")
    lines.append("- **Доступна с начала?** — поле `h_help` (`TRUE` — команда доступна сразу;")
    lines.append("  `FALSE` — только после «открытия» (в 5.4.4 — run-команды).")
    lines.append("")
    lines.append("## Специальные строки (NUL)\n")
    lines.append("- Две записи с ключом `\\0` — это не команды, а строки-легенды:")
    lines.append("  `<SHIFT><dir>: run that way` и `<CTRL><dir>: run till adjacent`.")
    lines.append("")
    lines.append("## Обозначения направлений\n")
    lines.append("- `<dir>` в описании — направление (например, `h`, `j`, `k`, `l`, `y`, `u`, `b`, `n`).")
    lines.append("- `f` — «fight till death or near death» (сражаться, пока не умрёшь или почти не умрёшь).")
    lines.append("- `F` — «fight till either of you dies» (сражаться, пока один из вас не умрёт).")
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

    c544 = parse_544(extract_block(t544))
    c545j = parse_545j(extract_block(t545j))

    print(f"5.4.4:  helpstr={len(c544)}")
    print(f"5.4.5j: helpstr={len(c545j)}")

    if len(c544) != len(c545j):
        print("\n! Разное число записей — проверьте парсинг.")
        sys.exit(1)

    mismatches = 0
    for i, (a, b) in enumerate(zip(c544, c545j)):
        diffs = []
        if a["key"] != b["key"]: diffs.append("key")
        if a["desc"] != b["desc"]: diffs.append("desc")
        if a["avail"] != b["avail"]: diffs.append("avail")
        if diffs:
            mismatches += 1
            print(f"  ! {a['key']}: расхождения: {', '.join(diffs)}")

    if mismatches == 0:
        print(f"\nOK: все {len(c544)} записей совпали между 5.4.4 и 5.4.5j.")

    out_file.parent.mkdir(parents=True, exist_ok=True)
    out_file.write_text(render(c544), encoding="utf-8")
    print(f"\nЗаписано: {out_file}")


if __name__ == "__main__":
    main()
