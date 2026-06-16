import os
import pymysql
import csv

# ข้อมูลการเชื่อมต่อกับฐานข้อมูล
connection = pymysql.connect(
    host='YOUR_HOST_NAME',
    user='YOUR_USERNAME',
    password='YOUR_PASSWORD',
    database='YOUR_DATABASE_NAME'
)

cursor = connection.cursor()

# โฟลเดอร์ที่เก็บไฟล์ .csv
input_folder = r"C:\Users\qUE02\OneDrive\Desktop\txttocsv\import-invitation\output9"

# วนลูปไฟล์ทั้งหมดในโฟลเดอร์
for file_name in os.listdir(input_folder):
    if file_name.endswith(".csv"):  # ตรวจสอบว่าเป็นไฟล์ .csv
        csv_file = os.path.join(input_folder, file_name)  # ระบุ path ของไฟล์ .csv
        
        # อ่านไฟล์ CSV และแทรกข้อมูลลงในฐานข้อมูล
        with open(csv_file, 'r') as file:
            reader = csv.reader(file)
            next(reader)  # ข้ามหัวแถว
            for row in reader:
                if row[0][:5] != "Staff":
                    selected_fields = [row[0], row[8], row[10], row[1], row[2], row[3], row[4], row[6], row[7], row[5]]  # ดึงข้อมูลจากคอลัมน์ที่ต้องการ
                    cursor.execute("""
                        INSERT INTO pt_invitation (EDR_id, Link, F_name, AT_code, Wallet_type, Service_type, TT_code, IN_date,IN_time,T_date)
                        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                    """, selected_fields)

        # บันทึกการเปลี่ยนแปลง
        connection.commit()
        print(f"ข้อมูลจากไฟล์ {file_name} ถูกนำเข้าเรียบร้อยแล้ว!")

        

# ปิดการเชื่อมต่อ
cursor.close()
connection.close()

print("นำเข้าข้อมูลทั้งหมดจากไฟล์ .csv เสร็จสิ้น!")
