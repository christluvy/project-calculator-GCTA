import json
from datetime import datetime

class Riwayat:
    def __init__(self, nama_file="riwayat.json"):
        self.nama_file = nama_file
        self.data = []
        self.muat()

    def tambah(self, angka1, op, angka2, hasil):
        self.data.append({
            "waktu": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "ekspresi": f"{angka1} {op} {angka2}",
            "hasil": hasil,
        })
        self.simpan()

    def tampilkan(self):
        if not self.data:
            print("Riwayat masih kosong.")
            return
        for i, item in enumerate(self.data, start=1):
            print(f"{i}. [{item['waktu']}] {item['ekspresi']} = {item['hasil']}")

    def hapus(self):
        self.data = []
        self.simpan()

    def simpan(self):
        with open(self.nama_file, "w") as f:
            json.dump(self.data, f, indent=2)

    def muat(self):
        try:
            with open(self.nama_file) as f:
                self.data = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            self.data = []