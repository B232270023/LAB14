#!/usr/bin/env python3
"""
Лаб 14, Ажил 5: өгөгдлийн чанарын дүрэмд суурилсан шалгалт.

Ажиллуулах:  python3 check_staff.py staff.csv units.csv
Спецификаци: DATA_DICTIONARY.md

Функц бүр [(мөрийн_дугаар, шалтгаан), ...] жагсаалт буцаана.
Шалтгаан нь богино дүрмийн код байна (жишээ: "U1" эсвэл "U1 яг ижил мөр").
Нэг мөр нэг хэмжүүрт хэд хэдэн шалтгаантай байж болно. ДҮГНЭЛТ хэсэгт мөрийг
нэг л удаа тоолно.

Зөвхөн Python стандарт сан хэрэглэхэд хангалттай (csv, re, datetime, collections).
"""
import csv
import re
import sys
from collections import Counter
from datetime import date
from unicodedata import name as unicode_name

AS_OF = date(2026, 9, 1)
FRESH_SINCE = date(2024, 9, 1)
REQUIRED = (
    "staff_id", "lastname", "firstname", "unit_id", "unit_name", "job_title",
    "education", "email", "hire_date", "updated_at",
)
OPTIONAL = ("ext_phone", "room")
JOB_TITLES = {
    "Профессор", "Дэд профессор", "Ахлах багш", "Багш", "Туслах багш",
    "Мэргэжилтэн", "Ахлах мэргэжилтэн", "Нягтлан бодогч", "Номын санч",
    "Инженер", "Менежер",
}
EDUCATION_LEVELS = {"Бакалавр", "Магистр", "Доктор"}
PLACEHOLDERS = {"-", "0", "мэдээлэл байхгүй", "мэдээлэл байхгvй"}
EMAIL_FORMAT = re.compile(r"[^\s@,;]+@[^\s@,;.]+(?:\.[^\s@,;.]+)+")


def load(path):
    """CSV-г [(мөрийн_дугаар, dict), ...] болгоно. Толгой = 1-р мөр."""
    rows = []
    with open(path, encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append((reader.line_num, row))
    return rows


# ------------------------------------------------------------------ Uniqueness
def check_uniqueness(rows):
    found = []
    seen = set()
    first_person_by_id = {}
    for n, r in rows:
        key = tuple(r.values())
        if key in seen:
            found.append((n, "U1 яг ижил мөр"))
        seen.add(key)
        if all(has_value(r[field]) for field in ("staff_id", "lastname", "firstname")):
            person = (r["lastname"], r["firstname"])
            first_person = first_person_by_id.setdefault(r["staff_id"], person)
            if first_person != person:
                found.append((n, "U2 staff_id өөр хүнд давхар олгогдсон"))
    return found


def has_value(value):
    if value is None:
        return False
    normalized = value.strip().casefold()
    return bool(normalized) and normalized not in PLACEHOLDERS


# ------------------------------------------------------------------ Completeness
def check_completeness(rows):
    found = []
    for n, row in rows:
        for field in REQUIRED:
            if not has_value(row[field]):
                found.append((n, f"C1 {field}: шаардлагатай утга дутуу"))
        for field in OPTIONAL:
            value = row[field]
            if value and not has_value(value):
                found.append((n, f"C2 {field}: орлуулагч утга"))
    return found


def parse_date(value):
    if not value or not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", value):
        return None
    try:
        return date.fromisoformat(value)
    except ValueError:
        return None


def is_cyrillic_letter(character):
    return character.isalpha() and unicode_name(character, "").startswith("CYRILLIC ")


def valid_room(value):
    if re.fullmatch(r"[0-9]{3}", value):
        return True
    return (
        len(value) == 4
        and re.fullmatch(r"[0-9]{3}", value[:3]) is not None
        and is_cyrillic_letter(value[-1])
        and value[-1].islower()
    )


# ------------------------------------------------------------------ Validity
def check_validity(rows):
    found = []
    for n, row in rows:
        if has_value(row["staff_id"]) and not re.fullmatch(r"S[0-9]{5}", row["staff_id"]):
            found.append((n, "V1 staff_id: S + 5 орон"))
        email = row["email"]
        if has_value(email) and not EMAIL_FORMAT.fullmatch(email):
            found.append((n, "V2 email: нэг хаяг, локал@домэйн.tld"))
        phone = row["ext_phone"]
        if has_value(phone) and not re.fullmatch(r"[0-9]{4}", phone):
            found.append((n, "V3 ext_phone: яг 4 орон"))
        if has_value(row["room"]) and not valid_room(row["room"]):
            found.append((n, "V4 room: 3 орон ба боломжит нэг кирилл жижиг үсэг"))
        hire = parse_date(row["hire_date"])
        if has_value(row["hire_date"]) and (hire is None or hire > AS_OF):
            found.append((n, "V5 hire_date: формат эсвэл хүчинтэй огнооны хязгаар"))
        if has_value(row["updated_at"]) and parse_date(row["updated_at"]) is None:
            found.append((n, "V6 updated_at: YYYY-MM-DD календарийн огноо"))
    return found


# ------------------------------------------------------------------ Consistency
def check_consistency(rows):
    found = []
    for n, row in rows:
        for field in ("lastname", "firstname"):
            value = row[field]
            if not has_value(value):
                continue
            if any(not (ch == "-" or ch.isspace() or is_cyrillic_letter(ch)) for ch in value):
                found.append((n, f"S1 {field}: кирилл үсэг эсвэл зураас"))
            if any(ch.isspace() for ch in value):
                found.append((n, f"S2 {field}: илүү зай"))
        if has_value(row["job_title"]) and row["job_title"] not in JOB_TITLES:
            found.append((n, "S3 job_title: жагсаалтаас гадуур"))
        if has_value(row["education"]) and row["education"] not in EDUCATION_LEVELS:
            found.append((n, "S4 education: жагсаалтаас гадуур"))
    return found


# ------------------------------------------------------------------ Accuracy
def check_accuracy(rows, units):
    found = []
    for n, row in rows:
        unit_id = row["unit_id"]
        unit_name = row["unit_name"]
        if not has_value(unit_id):
            continue
        if unit_id not in units:
            found.append((n, "A1 unit_id: лавлахад алга"))
        elif has_value(unit_name) and units[unit_id] != unit_name:
            found.append((n, "A2 unit_name: лавлах нэртэй таараагүй"))
    return found


# ------------------------------------------------------------------ Timeliness
def check_timeliness(rows):
    found = []
    for n, row in rows:
        value = row["updated_at"]
        updated = parse_date(value) if has_value(value) else None
        if updated is not None and updated < FRESH_SINCE:
            found.append((n, "T1 updated_at: 2 жилээс илүү хуучирсан"))
    return found


# ------------------------------------------------------------------ De-identification
def k_anonymity(rows, qi=("unit_id", "job_title", "education")):
    """Хагас таниулагч (qi) хослол нь ГАНЦХАН мөрт таарч буй (k=1) мөрийн дугаарууд."""
    keys = [(n, tuple(row[field] for field in qi)) for n, row in rows]
    counts = Counter(key for _, key in keys)
    return [n for n, key in keys if counts[key] == 1]


# ======================================================== өөрчлөх шаардлагагүй
DIMENSIONS = [
    ("Uniqueness", check_uniqueness), ("Completeness", check_completeness),
    ("Validity", check_validity), ("Consistency", check_consistency),
    ("Accuracy", check_accuracy), ("Timeliness", check_timeliness),
]


def run(staff_path, units_path):
    rows = load(staff_path)
    units = {r["unit_id"]: r["unit_name"] for _, r in load(units_path)}
    total, summary = len(rows), {}
    for dim, fn in DIMENSIONS:
        found = fn(rows, units) if dim == "Accuracy" else fn(rows)
        print(f"\n== {dim} ==")
        for n, why in found:
            print(f"  Мөр {n}: {why}")
        summary[dim] = len({n for n, _ in found})
    print(f"\nДҮГНЭЛТ (нийт {total} мөр)")
    print(f"{'Хэмжүүр':<14}{'Зөрчилтэй мөр':>15}{'Оноо':>9}")
    for dim, _ in DIMENSIONS:
        b = summary[dim]
        print(f"{dim:<14}{b:>15}{100 * (total - b) / total:>8.1f}%")
    print(f"\nk-anonymity (unit_id, job_title, education): ганц таарах (k=1) мөр — {len(k_anonymity(rows))}")
    return summary


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Хэрэглээ: python3 check_staff.py staff.csv units.csv")
    run(sys.argv[1], sys.argv[2])
