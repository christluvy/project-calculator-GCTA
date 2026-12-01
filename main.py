"""
main.py
Program utama kalkulator: menyambungkan menu, operasi, validasi, dan riwayat.
"""

from menu import tampilkan_menu, minta_pilihan, minta_dua_angka, tanya_lanjut
from operasi_tambah_kurang import tambah, kurang
from operasi_kali_bagi import kali, bagi
from validasi import validasi_pembagian
from riwayat import Riwayat

# Pilihan menu -> (simbol operator, fungsi yang dipanggil)
OPERASI = {
    "1": ("+", tambah),
    "2": ("-", kurang),
    "3": ("*", kali),
    "4": ("/", bagi),
}


def jalankan():
    riwayat = Riwayat()

    while True:
        tampilkan_menu()
        pilihan = minta_pilihan()

        if pilihan == "0":
            break

        simbol, fungsi = OPERASI[pilihan]
        angka1, angka2 = minta_dua_angka()

        try:
            validasi_pembagian(simbol, angka2)
        except ValueError as pesan:
            print("Error:", pesan)
        else:
            hasil = fungsi(angka1, angka2)
            print(f"Hasil: {angka1} {simbol} {angka2} = {hasil}")
            riwayat.tambah(angka1, simbol, angka2, hasil)

        if not tanya_lanjut():
            break

    print("\nRiwayat perhitungan:")
    riwayat.tampilkan()
    print("Terima kasih!")


if __name__ == "__main__":
    jalankan()