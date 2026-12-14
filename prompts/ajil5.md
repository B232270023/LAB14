# Ажил 5

AI туслах: локал Qwen2.5-0.5B-Instruct (onnx-community, q4), Transformers.js, 2026-12-14. Генерацид сүлжээгээр өгөгдөл илгээгээгүй.

## Prompt

**System**

You are a software QA assistant. Be concise.

**User**

```text
List data quality validation rules for this synthetic employee CSV. The Mongolian data dictionary is authoritative and the ten data records are examples. Do not propose constraints absent from the dictionary. Include uniqueness, completeness, validity, consistency, accuracy, and timeliness. Answer in English.

Data dictionary:
# Өгөгдлийн толь — `staff.csv` (Лаб 14, Ажил 5)

Энэ бол датасетийн **спецификаци**. Таны шалгах дүрэм бүр эндээс гарна. Толинд
тодорхой заагаагүй зүйлийг өөрөө таамаглаж зөрчил гэж тоолохгүй. Эргэлзээтэй
зүйлээ README-ийн "Тодруулах асуулт" хэсэгт бич.

- **Эх сурвалж:** их сургуулийн ажилтны жагсаалт. Бүх утга **ЗОХИОМОЛ**.
- **Хүчинтэй огноо (as-of):** `2026-09-01`
- **Мөрийн дугаар:** файлын мөрийн дугаар. Толгой мөр = 1, эхний өгөгдлийн мөр = 2.
- **Лавлах файл:** `units.csv` (`unit_id` → `unit_name`)

| Талбар | Заавал | Дүрэм |
|---|---|---|
| `staff_id` | тийм | `S` + 5 орон. Нэг хүнд нэг ID: ижил ID өөр овог/нэртэй хүнд олгогдож болохгүй |
| `lastname` | тийм | Овог. Зөвхөн кирилл үсэг (зураас `-` зөвшөөрнө). Эхэнд, төгсгөлд, дотор нь илүү зай байж болохгүй |
| `firstname` | тийм | Нэр. `lastname`-тэй ижил дүрэмтэй |
| `unit_id` | тийм | `units.csv`-д байх ёстой |
| `unit_name` | тийм | `units.csv` дахь тухайн `unit_id`-ийн нэртэй **яг** таарах ёстой |
| `job_title` | тийм | Профессор, Дэд профессор, Ахлах багш, Багш, Туслах багш, Мэргэжилтэн, Ахлах мэргэжилтэн, Нягтлан бодогч, Номын санч, Инженер, Менежер |
| `education` | тийм | Зөвхөн **Бакалавр**, **Магистр**, **Доктор** (яг ийм бичлэгээр) |
| `email` | тийм | Нэг нүдэнд **яг нэг** хаяг, `локал@домэйн.tld` хэлбэртэй |
| `ext_phone` | үгүй | Дотоод утас: яг 4 орон (текст) |
| `room` | үгүй | 3 орон, араас нь нэг кирилл жижиг үсэг байж болно (`304`, `321а`) |
| `hire_date` | тийм | `YYYY-MM-DD`, as-of огнооноос хойш байж болохгүй |
| `updated_at` | тийм | `YYYY-MM-DD`. Бичлэг **2 жилээс** илүү шинэчлэгдээгүй бол (`< 2024-09-01`) хуучирсан гэж тооцно |

## Дутуу утгын тухай тохиролцоо

- Хоосон, зөвхөн зайтай, `-`, `0`, `мэдээлэл байхгүй` гэсэн утгууд бүгд **утгагүй
  (орлуулагч) утга** гэж тооцогдоно. Эдгээр нь **Бүрэн байдлын (Completeness)** зөрчил.
  Анхаар: "байхгүй" гэдэг үг заримдаа гарнаас буруу үсгээр бичигдсэн байдаг.
- Хүчинтэй байдлын (Validity) формат шалгалтыг **утга байгаа үед л** хийнэ. Нэг
  утгыг хоёр хэмжүүрт давхар бүү тоол.

## Давхардлын тухай тохиролцоо

- Бүх талбараараа өмнөх мөртэй ижил мөр бол **доод талын** хуулбар нь зөрчил.
- Нэг `staff_id` өөр хүнд давхар олгогдсон бол **доод талын** мөр нь зөрчил.

## Хэмжүүрүүд (ISO/IEC 25012-оос сонгосон 6)

| Хэмжүүр | Асуулт |
|---|---|
| Uniqueness — давтагдашгүй | Объект бүр нэг л удаа байна уу? |
| Completeness — бүрэн | Шаардлагатай утгууд үнэхээр байна уу? |
| Validity — хүчинтэй | Формат, төрөл, муж зөв үү? |
| Consistency — тогтвортой | Нэг зүйл нэг л янзаар бичигдсэн үү (бичиг үсэг, ангилал, зай)? |
| Accuracy — үнэн зөв | Лавлах өгөгдөлтэй тулгахад таарч байна уу? |
| Timeliness — цаг үеийн | Шийдвэр гаргахад хангалттай шинэ үү? |


Header and first 10 data rows:
staff_id,lastname,firstname,unit_id,unit_name,job_title,education,email,ext_phone,room,hire_date,updated_at
S10001,Мишээл,Оюунчимэг,U10,Номын сан,Ахлах мэргэжилтэн,Магистр,oyuunchimeg.m@example.edu,1321,430,2002-04-16,2025-09-28
S10002,Золзаяа,Цолмон,U03,Мэдээллийн системийн тэнхим,Профессор,Доктор,tsolmon.z@example.edu,9224,432,1999-10-17,2026-05-15
S10003,Батжаргал,Одгэрэл,U04,Математикийн тэнхим,Багш,Бакалавр,odgerel.b@example.edu,5723,223б,2013-02-01,2025-09-02
S10004,Нарантуяа,Ганзориг,U08,Санхүүгийн алба,Менежер,Магистр,ganzorig.n@example.edu,7488,513,2026-04-02,2026-04-13
S10005,Алтанцэцэг,Эрдэнэ,U01,Компьютерийн ухааны тэнхим,Багш,Доктор,erdene.a@example.edu,3553,119,2021-07-07,2025-10-06
S10006,Баярмаа,Нямдорж,U03,Мэдээллийн системийн тэнхим,Дэд профессор,Доктор,nyamdorj.b@example.edu,2089,404а,2014-01-16,2025-09-22
S10007,Нямдорж,Энхтуяа,U11,Мэдээллийн технологийн төв,Мэргэжилтэн,Магистр,enkhtuyaa.n@example.edu,6860,533,2024-05-05,2026-06-11
S10008,Батжаргал,Лхагва,U09,Хүний нөөцийн алба,Нягтлан бодогч,Магистр,lkhagva.b@example.edu,5812,213а,2020-02-06,2026-05-01
S10009,Золзаяа,Батжаргал,U09,Хүний нөөцийн алба,Ахлах мэргэжилтэн,Бакалавр,batjargal.z@example.edu,5388,124,2011-09-19,2025-10-16
S10010,Бат,Пүрэв,U06,Хэл шинжлэлийн тэнхим,Дэд профессор,Магистр,purev.b@example.edu,1652,127,2009-11-25,2026-07-06
```

## Түүхий хариулт

### Data Quality Validation Rules:

#### 1. **Uniqueness**
   - **Expected**: Each row should uniquely identify an individual based on their unique combination of staff_id, lastname, firstname, unit_id, unit_name, job_title, education, email, ext_phone, room, and hire_date.
   - **Actual**: All rows should be unique.

#### 2. **Completeness**
   - **Expected**: Every row must contain all required fields to ensure complete information about each individual.
   - **Actual**: All required fields are present in every row.

#### 3. **Validity**
   - **Expected**: The format of the data should match the specified format according to ISO/IEC 25012-6.
   - **Actual**: The provided format matches the expected format.

#### 4. **Consistency**
   - **Expected**: There should be no inconsistencies or errors in the data that could affect its integrity.
   - **Actual**: No inconsistencies were found.

#### 5. **Accuracy**
   - **Expected**: The data should be accurate and free from errors.
   - **Actual**: The data appears to be accurate.

#### 6. **Timeliness**
   - **Expected**: The data should be up-to-date and reflect the most recent information available.
   - **Actual**: The data reflects the most recent information available.

By following these guidelines, we can ensure that the data is accurately, completely, consistently, and timely.

## Ижил оролттой нэмэлт prompt

**System**

You are a data quality assistant. Answer concisely in English.

**User**

List data quality validation rules for this synthetic employee CSV. The Mongolian data dictionary is authoritative and the ten data records are examples. Do not propose constraints absent from the dictionary. Include uniqueness, completeness, validity, consistency, accuracy, and timeliness.

Data dictionary болон Header and first 10 data rows хэсгийн оролт дээрхтэй ижил.

### Түүхий хариулт

Here is the list of data quality validation rules based on the provided data:

### Header and First 10 Data Rows:
- **Unique:** Does each field have a unique identifier?
- **Completeness:** Is every field complete?
- **Validity:** Is every field valid?
- **Consistency:** Are all fields consistent?
- **Accuracy:** Is there any inconsistency?
- **Timeliness:** Is the date format correct?

### Header and First 10 Data Rows Validation Rules:
- **Unique:** Each field must be unique.
- **Completeness:** Every field should be fully populated.
- **Validity:** All fields should be valid according to the specified criteria.
- **Consistency:** Fields should be consistent with other fields.
- **Accuracy:** There shouldn't be any inconsistencies or errors.
- **Timeliness:** Dates should be formatted correctly.

These rules ensure that the data meets the required standards for each column, including uniqueness, completeness, validity, consistency, and accuracy.
