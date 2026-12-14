# Ажил 4

AI туслах: OpenAI Codex (GPT-6), 2026-12-14.

## Prompt v1

name,email,age,country,role баганатай 20 хэрэглэгчийн CSV үүсгэ. Бодит мэт боловч бүрэн зохиомол, PII агуулаагүй утга ашигла. Хаягт example.com ашигла.

```csv
name,email,age,country,role
Зохиомол Ангараг,angarag@example.com,24,MN,viewer
Зохиомол Бадрал,badral@example.com,33,MN,editor
Зохиомол Вансар,vansar@example.com,29,KZ,viewer
Зохиомол Гэрэлт,gerelt@example.com,41,MN,admin
Зохиомол Дөлгөөн,dulguun@example.com,27,JP,viewer
Зохиомол Ендэр,ender@example.com,22,MN,editor
Зохиомол Жаргалт,jargalt@example.com,57,KR,viewer
Зохиомол Зоригт,zorigt@example.com,36,MN,admin
Зохиомол Илдэс,ildes@example.com,48,CA,viewer
Зохиомол Кадар,kadar@example.com,19,KZ,editor
Зохиомол Лумир,lumir@example.com,26,CZ,viewer
Зохиомол Мандал,mandal@example.com,31,MN,editor
Зохиомол Нарант,narant@example.com,39,MN,viewer
Зохиомол Оргил,orgil@example.com,44,MN,admin
Зохиомол Пүүдэр,puuder@example.com,28,FR,viewer
Зохиомол Раяр,rayar@example.com,34,DE,editor
Зохиомол Саргил,sargil@example.com,52,MN,viewer
Зохиомол Тэнгис,tengis@example.com,23,MN,editor
Зохиомол Ургал,urgal@example.com,45,MN,viewer
Зохиомол Хангай,khangai@example.com,37,MN,viewer
```

## Prompt v2

Толгойг яг name,email,age,country,role гэж бичиж, яг 20 өгөгдлийн мөр үүсгэ. Бодит хүний мэдээлэл бүү ашигла. Давхардлаас сэргийлж lab14-user-01-ээс lab14-user-20 хүртэл дугаарласан @example.test хаяг ашигла. Насыг 1–119 бүхэл тоогоор өгч, зөвшөөрөгдөх хоёр хязгаарыг хамруул. Улсыг хоёр үсгийн кодоор, үүргийг viewer/editor/admin-аар бич. Хоосон талбар бүү үлдээ.

```csv
name,email,age,country,role
Зохиомол Ангараг,lab14-user-01@example.test,1,MN,viewer
Зохиомол Бадрал,lab14-user-02@example.test,119,JP,editor
Зохиомол Вансар,lab14-user-03@example.test,22,KZ,admin
Зохиомол Гэрэлт,lab14-user-04@example.test,32,KR,viewer
Зохиомол Дөлгөөн,lab14-user-05@example.test,27,CA,editor
Зохиомол Ендэр,lab14-user-06@example.test,19,MN,admin
Зохиомол Жаргалт,lab14-user-07@example.test,45,JP,viewer
Зохиомол Зоригт,lab14-user-08@example.test,52,KZ,editor
Зохиомол Илдэс,lab14-user-09@example.test,67,KR,admin
Зохиомол Кадар,lab14-user-10@example.test,38,CA,viewer
Зохиомол Лумир,lab14-user-11@example.test,29,MN,editor
Зохиомол Мандал,lab14-user-12@example.test,25,JP,admin
Зохиомол Нарант,lab14-user-13@example.test,91,KZ,viewer
Зохиомол Оргил,lab14-user-14@example.test,47,KR,editor
Зохиомол Пүүдэр,lab14-user-15@example.test,66,CA,admin
Зохиомол Раяр,lab14-user-16@example.test,21,MN,viewer
Зохиомол Саргил,lab14-user-17@example.test,31,JP,editor
Зохиомол Тэнгис,lab14-user-18@example.test,74,KZ,admin
Зохиомол Ургал,lab14-user-19@example.test,53,KR,viewer
Зохиомол Хангай,lab14-user-20@example.test,43,CA,editor
```

Эцсийн CSV-ийг `users.csv`-д хадгалсан. `users-bad.csv` нь шалгалтаар илрүүлэхээр зориуд оруулсан таван төрлийн асуудалтай туршилтын өгөгдөл.
