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
input_folder = r"C:\Users\qUE02\OneDrive\Desktop\txttocsv\import-datacollection\output9"

# valid_time_pattern = re.compile(r'^\d{1,2}:\d{1,2}:\d{1,2}$')
time_pattern = re.compile(r'^\d{2}:\d{2}:\d{2}$')  # ตรวจสอบฟอร์แมต HH:MM:SS


# วนลูปไฟล์ทั้งหมดในโฟลเดอร์
for file_name in os.listdir(input_folder):
    if file_name.endswith(".csv"):
        csv_file = os.path.join(input_folder, file_name)
        
        with open(csv_file, 'r', encoding='utf-8') as file:
            reader = csv.reader(file)
            next(reader)  # ข้ามหัวแถว
            next(reader)  # ข้ามหัวแถว
            next(reader)  # ข้ามหัวแถว
            
            with connection.cursor() as cursor:
                for row in reader:
                    # ดึงฟิลด์ที่ต้องการ
                    customer_code = row[34]
                    response_date = row[0]

                    cursor.execute("""
                        INSERT INTO survey_responses (customer_code, response_date)
                        VALUES (%s, %s)
                        ON DUPLICATE KEY UPDATE
                            response_date = VALUES(response_date),
                            updated_at = CURRENT_TIMESTAMP;
                    """, (customer_code, response_date))

        connection.commit()
        print(f"ข้อมูลจากไฟล์ {file_name} ถูกนำเข้าเรียบร้อยแล้ว!")


        

# ปิดการเชื่อมต่อ
cursor.close()
connection.close()

print("นำเข้าข้อมูลทั้งหมดจากไฟล์ .csv เสร็จสิ้น!")
