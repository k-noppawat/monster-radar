import requests

new_data = {
    "name": "มังกรเพลิง",
    "hp": 1500
}

print("กำลังส่งข้อมูลไปที่เซิร์ฟเวอร์...")
response = requests.post("http://127.0.0.1:5000/api/monsters", json=new_data)

print("เซิร์ฟเวอร์ตอบกลับมาว่า:", response.json())