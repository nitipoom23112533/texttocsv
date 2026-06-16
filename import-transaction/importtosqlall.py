import os
import pymysql
import csv
import re

# ข้อมูลการเชื่อมต่อกับฐานข้อมูล
connection = pymysql.connect(
    host='YOUR_HOST_NAME',
    user='YOUR_USERNAME',
    password='YOUR_PASSWORD',
    database='YOUR_DATABASE_NAME'
)

cursor = connection.cursor()

# โฟลเดอร์ที่เก็บไฟล์ .csv
input_folder = r"C:\Users\qUE02\OneDrive\Desktop\txttocsv\import-transaction\output9"
# valid_time_pattern = re.compile(r'^\d{1,2}:\d{1,2}:\d{1,2}$')
time_pattern = re.compile(r'^\d{2}:\d{2}:\d{2}$')  # ตรวจสอบฟอร์แมต HH:MM:SS

def validate_time(time_str):
    if not time_pattern.match(time_str):  # ตรวจสอบว่าอยู่ในฟอร์แมตที่ถูกต้องหรือไม่
        return "00:00:00"
    try:
        hours, minutes, seconds = map(int, time_str.split(":"))

        if seconds > 59:
            seconds = 0
            minutes += 1  # เพิ่มนาทีขึ้น 1

        if minutes > 59:
            minutes = 0
            hours += 1  # เพิ่มชั่วโมงขึ้น 1

        if hours > 23:
            return "00:00:00"  # ถ้าชั่วโมงเกิน 23 ให้รีเซ็ตเป็น 00:00:00

        return f"{hours:02}:{minutes:02}:{seconds:02}"  # คืนค่าเวลาที่ถูกต้อง
    except ValueError:
        return "00:00:00"  # ถ้ามีข้อผิดพลาดในการแปลงค่า

# วนลูปไฟล์ทั้งหมดในโฟลเดอร์
for file_name in os.listdir(input_folder):
    if file_name.endswith(".csv"):
        csv_file = os.path.join(input_folder, file_name)
        
        with open(csv_file, 'r') as file:
            reader = csv.reader(file)
            next(reader)  # ข้ามหัวแถว
            for row in reader:
                row[6] = validate_time(row[6]) if row[6] else "00:00:00"  # ตรวจสอบเวลา

                selected_fields = [row[0], row[1], row[2], row[3], row[4], row[5], row[6], row[7]]
                cursor.execute("""
                    INSERT INTO pt_transaction (Customer_code, AT_code, Wallet_type, Service_type, TT_code, T_date, T_time, F_name)
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                """, selected_fields)
        
        connection.commit()
        print(f"ข้อมูลจากไฟล์ {file_name} ถูกนำเข้าเรียบร้อยแล้ว!")

        

# ปิดการเชื่อมต่อ
cursor.close()
connection.close()

print("นำเข้าข้อมูลทั้งหมดจากไฟล์ .csv เสร็จสิ้น!")
