import csv
import os

# กำหนดโฟลเดอร์ที่มีไฟล์ .txt และที่เก็บไฟล์ .csv
# input_folder = r"C:\Users\qUE02\OneDrive\Desktop\txttocsv\import-invitation\input9"
# output_folder = r"C:\Users\qUE02\OneDrive\Desktop\txttocsv\import-invitation\output9"

input_folder = r"C:\Users\qUE02\OneDrive\Desktop\txttocsv\import-transaction\input9"
output_folder = r"C:\Users\qUE02\OneDrive\Desktop\txttocsv\import-transaction\output9"

# input_folder = r"C:\Users\qUE02\OneDrive\Desktop\txttocsv\import-customer\input9"
# output_folder = r"C:\Users\qUE02\OneDrive\Desktop\txttocsv\import-customer\output9"

# สร้างโฟลเดอร์ output หากยังไม่มี
os.makedirs(output_folder, exist_ok=True)

# วนลูปไฟล์ทั้งหมดในโฟลเดอร์ input
for file_name in os.listdir(input_folder):
    if file_name.endswith(".txt"):  # ตรวจสอบว่าเป็นไฟล์ .txt
        input_file = os.path.join(input_folder, file_name)
        output_file = os.path.join(output_folder, file_name.replace(".txt", ".csv"))

        # ลบนามสกุลไฟล์ออก
        file_name_without_extension = os.path.splitext(file_name)[0]
        
        # with open(input_file, 'r') as txt_file, open(output_file, 'w', newline='') as csv_file:
        with open(input_file, 'r', encoding='utf-8') as txt_file, open(output_file, 'w', newline='', encoding='utf-8') as csv_file:
            # ตัวแปรเพื่อเช็คว่าเป็นแถวแรกหรือไม่
            is_first_line = True
            
            # วนลูปอ่านไฟล์
            for line in txt_file:
                # แยกข้อมูลด้วย '|'
                row = line.strip().split('|')
                
                # ถ้าเป็นแถวแรกให้เพิ่ม "F_name"
                if is_first_line:
                    row.append("F_name")
                    is_first_line = False  # ตั้งค่าหลังจากแถวแรกจะไม่เป็นแถวแรกแล้ว
                else:
                    row.append(file_name_without_extension)
                # เขียนข้อมูลลงไฟล์ .csv
                csv_file.write(','.join(row) + '\n')
        
        print(f"แปลงไฟล์ {file_name} เสร็จเรียบร้อย -> {output_file}")

print("แปลงไฟล์ทั้งหมดเสร็จสมบูรณ์!")