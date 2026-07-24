class Monster:
    def __init__(self, name, hp):
        self.name = name
        self.hp = hp

    def show_status(self):
        print(f"มอนเตอร์{self.name} เหลือ hp อยู่ {self.hp}")

enemy_group = [
    Monster("สไลม์", "50"),
    Monster("ก็อบลิน", "80"),
    Monster("โครงกระดูก", "120"),
    Monster("ออร์ค", "250"),
    Monster("โทรลล์", "400"),
    Monster("แวมไพร์", "600"),
    Monster("โกเลมหิน", "800"),
    Monster("คิเมร่า", "1200"),
    Monster("มังกรเพลิง", "5000"),
    Monster("จอมมาร", "9999")
]

print("---Javis เช็คเลือดมอนเตอร์ที่เหลืออยู่ให้ที---")

for mon in enemy_group:
    mon.show_status()

print("---เหลือแค่นี้เองสินะ---")