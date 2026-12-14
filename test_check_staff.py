"""
Дүрэм бол КОД — тиймээс дүрмийг ч тестлэнэ (Лекц 8).
Хэмжүүр бүрд дор хаяж: нэг "зөрчил олох ёстой" тест, нэг "цэвэр мөрийг
зөрчил гэж тоолохгүй" тест бич (false positive-оос сэргийлнэ).

Ажиллуулах:  pytest -v
"""
from check_staff import (
    check_accuracy,
    check_completeness,
    check_consistency,
    check_timeliness,
    check_uniqueness,
    check_validity,
    k_anonymity,
)


def row(**kw):
    """Толины бүх дүрмийг хангасан ЦЭВЭР мөр. Шаардлагатай талбараа kw-ээр дар."""
    base = {
        "staff_id": "S10001", "lastname": "Бат", "firstname": "Болд",
        "unit_id": "U01", "unit_name": "Компьютерийн ухааны тэнхим",
        "job_title": "Багш", "education": "Магистр",
        "email": "bold.b@example.edu", "ext_phone": "1234", "room": "304",
        "hire_date": "2015-09-01", "updated_at": "2026-03-01",
    }
    base.update(kw)
    return base


def rows_of(*dicts):
    return [(n, d) for n, d in enumerate(dicts, start=2)]


def test_u1_exact_duplicate_is_found():
    rows = rows_of(row(), row())
    assert [n for n, _ in check_uniqueness(rows)] == [3]


def test_u1_clean_rows_have_no_duplicates():
    rows = rows_of(row(), row(staff_id="S10002", firstname="Сүх", email="sukh.b@example.edu"))
    assert check_uniqueness(rows) == []

def codes(found):
    return [(line, reason.split()[0]) for line, reason in found]


def test_u2_reused_id_flags_later_person():
    assert codes(check_uniqueness(rows_of(row(), row(lastname="Дорж")))) == [(3, "U2")]


def test_completeness_finds_blank_required_and_optional_placeholders():
    rows = rows_of(row(email="", ext_phone="0", room="мэдээлэл байхгvй"))
    assert codes(check_completeness(rows)) == [(2, "C1"), (2, "C2"), (2, "C2")]
    assert check_validity(rows) == []


def test_completeness_allows_blank_optional_fields():
    assert check_completeness(rows_of(row(ext_phone="", room=""))) == []


def test_validity_flags_formats_and_future_hire():
    rows = rows_of(row(
        staff_id="X10001",
        email="one@example.edu;two@example.edu",
        ext_phone="005",
        room="321a",
        hire_date="2026-09-02",
        updated_at="2026-02-30",
    ))
    assert codes(check_validity(rows)) == [
        (2, "V1"), (2, "V2"), (2, "V3"), (2, "V4"), (2, "V5"), (2, "V6"),
    ]


def test_validity_accepts_date_boundary_leading_zero_and_cyrillic_room():
    rows = rows_of(row(hire_date="2026-09-01", ext_phone="0007", room="321а"))
    assert check_validity(rows) == []


def test_consistency_flags_mixed_script_spaces_and_noncanonical_categories():
    rows = rows_of(row(lastname="Бoлд", firstname=" Цолмон", job_title="Багш ", education="магистр"))
    assert codes(check_consistency(rows)) == [(2, "S1"), (2, "S2"), (2, "S3"), (2, "S4")]


def test_consistency_accepts_cyrillic_and_canonical_categories():
    assert check_consistency(rows_of(row(lastname="Бат-Очир", firstname="Мөнх-Үйлс"))) == []


def test_accuracy_flags_unknown_id_and_wrong_name_separately():
    units = {"U01": "Компьютерийн ухааны тэнхим"}
    rows = rows_of(row(unit_id="U00"), row(unit_name="Математикийн тэнхим"))
    assert codes(check_accuracy(rows, units)) == [(2, "A1"), (3, "A2")]


def test_accuracy_accepts_exact_reference_match():
    units = {"U01": "Компьютерийн ухааны тэнхим"}
    assert check_accuracy(rows_of(row()), units) == []


def test_timeliness_flags_day_before_cutoff_only():
    rows = rows_of(row(updated_at="2024-08-31"), row(updated_at="2024-09-01"))
    assert codes(check_timeliness(rows)) == [(2, "T1")]


def test_timeliness_accepts_cutoff_and_leaves_invalid_date_to_validity():
    rows = rows_of(row(updated_at="2024-09-01"), row(updated_at="2022-02-30"))
    assert check_timeliness(rows) == []
    assert codes(check_validity(rows)) == [(3, "V6")]


def test_k_anonymity_reports_only_singleton_combinations():
    rows = rows_of(row(), row(firstname="Дорж"), row(unit_id="U02"))
    assert k_anonymity(rows) == [4]
