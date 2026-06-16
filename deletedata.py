import os
# import pandas as pd
from datetime import datetime

# 📌 ตั้งค่าโฟลเดอร์ที่เก็บไฟล์ CSV
# folder_path = "data_folder"
folder_path = r"C:\Users\qUE02\OneDrive\Desktop\txttocsv\testdeletdata"


# 📌 กำหนดช่วงวันที่ที่ต้องการลบข้อมูล
start_date = datetime(2024, 10, 1)
end_date = datetime(2024, 10, 5)

# 📌 วนลูปอ่านไฟล์ CSV ที่อยู่ในโฟลเดอร์
for filename in os.listdir(folder_path):
    if filename.startswith("KTB_RESEARCH_PROFILE_PAOTANG_") and filename.endswith(".csv"):
        try:
            # 📆 ดึงวันที่จากชื่อไฟล์ (รูปแบบ YYYYMMDD)
            file_date_str = filename.split("_")[-1].split(".csv")[0]
            file_date = datetime.strptime(file_date_str, "%Y%m%d")  # แปลงเป็น datetime
        except Exception as e:
            print(f"❌ ข้ามไฟล์ {filename} เนื่องจากรูปแบบวันที่ไม่ถูกต้อง")
            continue  # ข้ามไฟล์ที่ไม่สามารถอ่านวันที่ได้

        # 📌 ตรวจสอบว่าไฟล์อยู่ในช่วงที่ต้องการหรือไม่
        if start_date <= file_date <= end_date:
            file_path = os.path.join(folder_path, filename)
            print(f"🗑️ ลบข้อมูลในไฟล์: {filename}")

            # ✅ ล้างข้อมูลในไฟล์ CSV
            with open(file_path, "w") as file:
                file.truncate(0)  # ทำให้ไฟล์ว่างเปล่า

print("✅ ลบข้อมูลเสร็จสิ้น!")
