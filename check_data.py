"""Check the synthetic users CSV supplied as the first argument."""

import argparse
import csv
import re
from collections import defaultdict

FIELDS = ("name", "email", "age", "country", "role")
EXPECTED_ROWS = 20
EMAIL = re.compile(r"[^\s@,;]+@[^\s@,;.]+(?:\.[^\s@,;.]+)+")


def check_data(path):
    problems = []
    email_rows = defaultdict(list)
    count = 0

    with open(path, encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        if tuple(reader.fieldnames or ()) != FIELDS:
            return 0, ["Мөр 1: CSV-ийн толгой name,email,age,country,role байх ёстой"]

        for row in reader:
            line = reader.line_num
            count += 1
            if None in row:
                problems.append(f"Мөр {line}: илүү багана байна")
            values = {field: (row[field] or "").strip() for field in FIELDS}
            for field, value in values.items():
                if not value:
                    problems.append(f"Мөр {line}: {field} хоосон")

            email = values["email"]
            if email:
                if not EMAIL.fullmatch(email):
                    problems.append(f"Мөр {line}: и-мэйлийн формат буруу ({email})")
                email_rows[email.casefold()].append(line)

            age = values["age"]
            if age:
                try:
                    number = int(age)
                except ValueError:
                    problems.append(f"Мөр {line}: age={age} бүхэл тоо байх ёстой")
                else:
                    if not 0 < number < 120:
                        problems.append(f"Мөр {line}: age={age} зөв мужаас гадуур")

    if count != EXPECTED_ROWS:
        problems.append(f"Мөрийн тоо: {EXPECTED_ROWS} байх ёстой, {count} байна")
    for email, lines in email_rows.items():
        if len(lines) > 1:
            locations = ", ".join(map(str, lines))
            problems.append(f"Мөр {locations}: {email} давхардсан")
    return count, problems


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file")
    args = parser.parse_args()
    try:
        count, problems = check_data(args.csv_file)
    except (OSError, UnicodeError, csv.Error) as error:
        parser.exit(2, f"CSV уншихад алдаа гарлаа: {error}\n")
    print(f"Файл: {args.csv_file}")
    print(f"Өгөгдлийн мөр: {count}")
    for problem in problems:
        print(problem)
    print(f"Нийт асуудал: {len(problems)}")
    return int(bool(problems))


if __name__ == "__main__":
    raise SystemExit(main())
