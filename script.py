from flask import Flask, jsonify, request
from flask_cors import CORS
import csv
import os

app = Flask(__name__)
CORS(app)

app.config["JASON_SORT_KEYS"] = False
app.config["JASON_AS_ASCII"] = False

current_dir = os.path.dirname(os.path.abspath(__file__))
FILE_NAME = os.path.join(current_dir, "monsters.csv")

def init_csv():

    if not os.path.isfile(FILE_NAME):
        with open(FILE_NAME, "w", encoding="utf-8-sig", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(['name', 'hp'])
            writer.writerow(['สไลม์', 50])
            writer.writerow(['ออร์ค', 250])
init_csv()

@app.route('/api/monsters', methods=['GET'])
def get_monster():
    monster_list = []

    with open(FILE_NAME, mode="r", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        for row in reader:

            monster_list.append({"name": row["name"], "hp": int(row["hp"])})

    return jsonify(monster_list)

@app.route('/api/monsters/', methods=['POST'])
def add_monster():
    new_monster = request.json

    with open(FILE_NAME, mode="a", encoding="utf-8-sig", newline="") as file:
        writer = csv.writer(file)

        writer.writerow([new_monster["name"], new_monster["hp"]])

    return jsonify({
        "status": "success",
        "message": "บันทึกลงไฟล์ CSV สำเร็จ",
        "new_monster": new_monster
    })

if __name__ == '__main__':
    app.run(port=5000)