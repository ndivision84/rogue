#!/usr/bin/env python3
"""
fix_rogue015.py — исправления по ROGUE-015:
  1. docs/data/armor.md        — примечание про AC / отображение Arm (10 − s_arm)
  2. docs/03_screen.md         — примечание переводчика про Arm
  3. docs/07_objects.md        — примечание про шкалу брони
  4. docs/appendix_armor.md    — примечание про AC
  5. docs/data/weapons.md      — легенда про 0x0 / short bow
  6. docs/data/monsters.md     — примечание про venus flytrap (%%%x0)

Запуск из корня репозитория:
    python3 tools/scripts/fix_rogue015.py
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def rep(text: str, old: str, new: str, fname: str) -> str:
    if old not in text:
        raise SystemExit(f"[NOT FOUND] {fname}: {old[:80]!r}")
    return text.replace(old, new, 1)


def fix_armor_md():
    p = ROOT / "docs/data/armor.md"
    text = p.read_text(encoding="utf-8")
    header = "## ⚠️ Важное замечание"
    idx = text.find(header)
    if idx == -1:
        raise SystemExit("[NOT FOUND] docs/data/armor.md: header")
    new_tail = (
        "## Примечание\n\n"
        "- Внутренняя шкала `a_class[]` в коде — нисходящая (`leather=8 … plate=3`).\n"
        "- В строке состояния (`io.c`, `status()`) отображается `Arm = 10 − s_arm`:\n"
        "  - без брони `s_arm = 10` → `Arm = 0` (None → 0);\n"
        "  - `leather armor` → `o_arm = 8` → `Arm = 2`;\n"
        "  - `plate mail` → `o_arm = 3` → `Arm = 7`.\n"
        "- Т.е. отображаемая шкала — восходящая (0→7) и **совпадает с таблицей оригинального руководства** (7.2).\n"
    )
    p.write_text(text[:idx] + new_tail, encoding="utf-8")


def fix_03_screen():
    p = ROOT / "docs/03_screen.md"
    text = p.read_text(encoding="utf-8")
    old = ("> **Прим. переводчика:** В оригинальном руководстве утверждается, что «чем выше это число, тем эффективнее броня». "
           "Однако в исходном коде массив `a_class[]` (см. `docs/data/armor.md`) имеет нисходящую шкалу: leather=8 … plate=3 — "
           "**меньше = лучше**. Возможно, отображаемое значение `Arm` вычисляется иначе (например, `10 − AC`). "
           "Рекомендуем проверить по исходникам.")
    new = ("> **Прим. переводчика:** В строке состояния (`io.c`, `status()`) отображается `Arm = 10 − s_arm`. "
           "Шкала на экране восходящая (0→7) и совпадает с оригинальным руководством: чем выше число, тем эффективнее броня. "
           "Внутренняя шкала `a_class[]` в коде — нисходящая (`leather=8 … plate=3`), см. `docs/data/armor.md`.")
    p.write_text(rep(text, old, new, "docs/03_screen.md"), encoding="utf-8")


def fix_07_objects():
    p = ROOT / "docs/07_objects.md"
    text = p.read_text(encoding="utf-8")
    old = ("> - Шкала в таблице руководства (0→7, «больше = лучше») отличается от `a_class[]` в коде "
           "(leather=8 … plate=3, меньше = лучше). Подробнее — в `docs/data/armor.md`.")
    new = ("> - Шкала защиты в таблице руководства (0→7) совпадает с отображаемым значением `Arm = 10 − s_arm` "
           "(см. `docs/03_screen.md`, `docs/data/armor.md`). Внутренняя шкала `a_class[]` в коде — нисходящая "
           "(`leather=8 … plate=3`).")
    p.write_text(rep(text, old, new, "docs/07_objects.md"), encoding="utf-8")


def fix_appendix_armor():
    p = ROOT / "docs/appendix_armor.md"
    text = p.read_text(encoding="utf-8")
    old = ("- Оригинальное руководство (раздел 7.2) приводит таблицу (0→7, «больше = лучше») — расхождение с кодом "
           "зафиксировано в `docs/data/armor.md` и в примечании к `docs/03_screen.md`.")
    new = ("- Оригинальное руководство (раздел 7.2) приводит таблицу (0→7, «больше = лучше»). Это совпадает с "
           "отображаемым `Arm = 10 − s_arm` (см. `docs/data/armor.md`, `docs/03_screen.md`). Внутренняя шкала "
           "`a_class[]` — нисходящая (8…3).")
    p.write_text(rep(text, old, new, "docs/appendix_armor.md"), encoding="utf-8")


def fix_weapons_data():
    p = ROOT / "docs/data/weapons.md"
    text = p.read_text(encoding="utf-8")
    old = "- **0x0** — нет урона (лук в рукопашную)."
    new = "- **0x0** — нет урона (в таблице оружия таких значений нет; у `short bow` урон в рукопашную — `1x1`)."
    p.write_text(rep(text, old, new, "docs/data/weapons.md"), encoding="utf-8")


def fix_monsters_data():
    p = ROOT / "docs/data/monsters.md"
    text = p.read_text(encoding="utf-8")
    if "venus flytrap" not in text or "%%%x0" not in text:
        raise SystemExit("[NOT FOUND] docs/data/monsters.md: venus flytrap/%%%x0")
    if "специальное значение" in text:
        print("  info: monsters.md — примечание уже есть")
        return
    note = ("\n## Примечание\n\n"
            "- `venus flytrap`: урон `%%%x0` — специальное значение, задаётся программно при генерации "
            "(см. комментарий в `extern.c`).\n")
    p.write_text(text.rstrip() + "\n" + note, encoding="utf-8")


def main():
    fix_armor_md()
    fix_03_screen()
    fix_07_objects()
    fix_appendix_armor()
    fix_weapons_data()
    fix_monsters_data()
    print("OK: ROGUE-015 fix applied")


if __name__ == "__main__":
    main()
