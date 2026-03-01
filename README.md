Tourism Dashboard
แดชบอร์ดแสดงผลข้อมูลการท่องเที่ยวแบบ Interactive พัฒนาด้วย Dash และ Plotly เพื่อวิเคราะห์แนวโน้มการเดินทางตามปีและภูมิภาค

ความสามารถของระบบ

- เลือกดูข้อมูลตาม ปี (Year)

- เลือกดูข้อมูลตาม ภูมิภาค (Region)

- แสดงผลผ่านกราฟ:

Line Chart (แนวโน้มรายปี)

Bar Chart (เปรียบเทียบแต่ละภูมิภาค)

Pie Chart (สัดส่วนการเดินทาง)


วิธีรันโปรเจกต์
 1.สร้าง Virtual Environment
python -m venv venv

เปิดใช้งาน (Windows)

venv\Scripts\activate
 2.ติดตั้งไลบรารี
pip install dash plotly pandas

หรือ

pip install -r requirements.txt
 3.รันโปรแกรม
python app.py

เปิดเบราว์เซอร์ไปที่
http://127.0.0.1:8050/

