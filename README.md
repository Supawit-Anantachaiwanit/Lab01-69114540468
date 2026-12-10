# textkit (Lab 4)

เครื่องมือจัดการข้อความ ต่อยอดจาก Lab 3 ใน Lab นี้โค้ดเขียนเสร็จแล้ว งานของคุณคือ **ตั้งค่าสภาพแวดล้อม** ให้ใครก็ติดตั้งและรันได้
และ **ย้ายค่าตั้งค่าและความลับออกจากโค้ด** ไปไว้ในไฟล์ `.env`

## การติดตั้ง

ต้องมี Git และ Python 3.12 ขึ้นไป

```
git clone https://github.com/Supawit-Anantachaiwanit/lab01-69114540468.git
cd lab01-69114540468
git switch lab4
python3 -m venv .venv
source .venv/bin/activate        # Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

ถ้าใช้ uv: `uv venv --python 3.12 .venv` แล้ว `uv pip install -r requirements.txt`

## การตั้งค่า

คัดลอก `.env.example` เป็น `.env` (ไว้ชั้นเดียวกับ `main.py`) แล้วเติมค่าของตนเอง

```
cp .env.example .env
```

| ตัวแปร | ความหมาย |
|---|---|
| `APP_NAME` | ชื่อแอป ค่าเริ่มต้น `textkit` |
| `API_KEY` | key ของบริการ (ความลับ) |
| `MAX_WORDS` | จำนวนคำสูงสุดที่ `shorten()` ใช้ ค่าเริ่มต้น `5` |
| `STUDENT_ID` | รหัสนักศึกษา 11 หลัก |

เขียนแบบ `ชื่อ=ค่า` ไม่เว้นวรรครอบ `=` และไม่ใส่เครื่องหมายคำพูด
ไฟล์ `.env` ถูกกันไว้ใน `.gitignore` ห้าม commit หรือส่งต่อให้ผู้อื่น

## การรัน

```
python main.py
pytest -v
```

## ผู้จัดทำ

69114540468 ศุภวิชญ์ อนันตชัยวณิช
