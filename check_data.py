#!/usr/bin/env python3
import csv
import re
import sys
from collections import defaultdict

COLUMNS = ["name", "email", "age", "country", "role"]
EXPECTED_ROWS = 20  
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[A-Za-z]{2,}$")


def check(path):
    problems = [] 

    with open(path, encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        missing = [c for c in COLUMNS if c not in (reader.fieldnames or [])]
        if missing:
            print(f"Алдаа: дутуу багана: {', '.join(missing)}")
            return 1
        rows = [(n, r) for n, r in enumerate(reader, start=2)]

    print(f"Мөрийн тоо: {len(rows)} (толгойгүй)")
    if len(rows) != EXPECTED_ROWS:
        problems.append((1, f"мөрийн тоо {len(rows)} — {EXPECTED_ROWS} байх ёстой"))

    emails = defaultdict(list)
    for n, r in rows:
        for c in COLUMNS:
            v = r.get(c)
            if v is None or v.strip() == "":
                problems.append((n, f"{c} хоосон"))

        email = (r.get("email") or "").strip()
        if email:
            if not EMAIL_RE.match(email):
                problems.append((n, f"email={email} — формат буруу"))
            emails[email.lower()].append(n)

        age = (r.get("age") or "").strip()
        if age:
            try:
                a = int(age)
                if not (0 < a < 120):
                    problems.append((n, f"age={a} — мужаас гадуур"))
            except ValueError:
                problems.append((n, f"age={age} — тоо биш"))

    for email, ns in emails.items():
        if len(ns) > 1:
            problems.append((ns[0], f"Мөр {', '.join(map(str, ns))}: {email} давхардсан"))

    for n, msg in sorted(problems, key=lambda p: p[0]):
        print(msg if msg.startswith("Мөр ") else f"Мөр {n}: {msg}")

    print(f"\nДүн: {len(problems)} асуудал олдлоо." if problems else "\nДүн: асуудал олдсонгүй.")
    return 1 if problems else 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Хэрэглээ: python3 check_data.py users.csv")
    sys.exit(check(sys.argv[1]))
