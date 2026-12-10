"""ค่าตั้งค่าของ textkit (Lab 4)

อ่านค่าตั้งค่าและความลับจาก environment variable แทนการเขียนตรงในโค้ด
load_dotenv() โหลดค่าจากไฟล์ .env (อยู่ชั้นบนสุดของโปรเจกต์ และไม่ถูก commit) เข้าสู่ environment ก่อน
แล้วจึงอ่านแต่ละค่าด้วย os.getenv() พร้อมค่าเริ่มต้นที่ไม่ใช่ความลับ
"""
import os

from dotenv import load_dotenv

load_dotenv()

APP_NAME = os.getenv("APP_NAME", "textkit")
API_KEY = os.getenv("API_KEY", "")
MAX_WORDS = int(os.getenv("MAX_WORDS", "5"))
STUDENT_ID = os.getenv("STUDENT_ID", "")
