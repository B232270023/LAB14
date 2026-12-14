# Ажил 2

AI туслах: OpenAI Codex (GPT-6), 2026-12-14.

## Prompt 1 · Зөвхөн хэрэгжүүлэлт

Доорх кодын ажиглагдах зан төлөвийг хамгаалах pytest тест үүсгэ. Гадаад бизнесийн шаардлага таамаглахгүй. И-мэйл болон нууц үгийн энгийн, сөрөг, заагийн жишээг хамруул.

```python
def is_valid_email(email):
    if "@" not in email:
        return False
    if email.endswith("@test.com"):
        return False
    return True


def password_strength(pw):
    if len(pw) < 8:
        return "weak"
    has_digit = any(c.isdigit() for c in pw)
    has_alpha = any(c.isalpha() for c in pw)
    if has_digit and has_alpha:
        return "strong"
    return "medium"
```

### Хариулт

Одоогийн код нь `@` агуулсан, `@test.com`-оор төгсөөгүй хаягийг зөвшөөрнө. Тиймээс `person@@example.com`, `person@localhost`, `@example.com` бүгд `True` байна. 7 тэмдэгттэй нууц үг weak, дан үсэг эсвэл дан тоотой 8 тэмдэгт medium, үсэг тоо хосолсон 8 тэмдэгт strong байна. Гаралт [tests_ai_code_only/test_validators.py](../tests_ai_code_only/test_validators.py).

## Prompt 2 · Бүтэн starter модуль

Starter дахь [бүтэн `validators.py`](../validators.py)-ийн docstring болон анхны хэрэгжүүлэлтийг унш. Код спецификациас зөрвөл тестийг **спецификацийн дагуу** бич. Нууц үгийн 7/8 тэмдэгтийн зааг, дан үсэг/тоо, и-мэйлийн `@`-ийн тоо, домэйны цэг, local хэсэг, test.com-ын хоригийг хамруул. Заагаагүй нөхцөлийг тодруулах асуултад үлдээ.

Prompt-д ашигласан анхны бүтэн файл: `git show Starter:validators.py`.

### Хариулт

И-мэйлд есөн тохиолдол, нууц үгэнд долоон тохиолдол санал болгосон. Олон `@`, домэйнд цэггүй, зөвхөн local хэсэгт цэгтэй, local хэсэг хоосон тохиолдлууд `False` байх ёстой. Тодруулах зүйлд домэйны том, жижиг үсгийг адилтгах эсэх болон цэг домэйны эхэнд байж болох эсэх орсон. Гаралт [tests_ai/test_validators.py](../tests_ai/test_validators.py).
