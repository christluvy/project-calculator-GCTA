"""
menu.py
Bagian: Menu dan Input Pengguna (Kalkulator)

Fungsi di file ini hanya mengurus tampilan menu dan pengambilan input.
Perhitungan dikerjakan oleh anggota lain (modul operasi).
"""

PILIHAN_VALID = ("1", "2", "3", "4", "0")


def tampilkan_menu():
    """Menampilkan menu utama kalkulator."""
    print("\n" + "=" * 32)
    print("        KALKULATOR SEDERHANA")
    print("=" * 32)
    print("1. Penjumlahan (+)")
    print("2. Pengurangan (-)")
    print("3. Perkalian   (*)")
    print("4. Pembagian   (/)")
    print("0. Keluar")
    print("-" * 32)


def minta_pilihan():
    """
    Meminta pilihan menu dari pengguna.
    Terus mengulang sampai pilihan valid.
    Mengembalikan string: "1", "2", "3", "4", atau "0".
    """
    while True:
        pilihan = input("Pilih menu (0-4): ").strip()
        if pilihan in PILIHAN_VALID:
            return pilihan
        print("Pilihan tidak valid! Masukkan angka 0 sampai 4.")


def minta_angka(pesan):
    """
    Meminta satu angka dari pengguna.
    Terus mengulang sampai input berupa angka yang valid.
    Mengembalikan float.
    """
    while True:
        teks = input(pesan).strip().replace(",", ".")
        try:
            return float(teks)
        except ValueError:
            print("Input harus berupa angka! Coba lagi.")


def minta_dua_angka():
    """Meminta dua angka dari pengguna. Mengembalikan (angka1, angka2)."""
    angka1 = minta_angka("Masukkan angka pertama : ")
    angka2 = minta_angka("Masukkan angka kedua   : ")
    return angka1, angka2


def tanya_lanjut():
    """Menanyakan apakah pengguna ingin menghitung lagi. Mengembalikan True/False."""
    while True:
        jawab = input("Hitung lagi? (y/n): ").strip().lower()
        if jawab in ("y", "ya"):
            return True
        if jawab in ("n", "t", "tidak"):
            return False
        print("Jawab dengan 'y' atau 'n'.")


# Bagian ini hanya jalan jika file dijalankan langsung (untuk uji coba)
if __name__ == "__main__":
    tampilkan_menu()
    pilihan = minta_pilihan()
    print(f"Kamu memilih: {pilihan}")
    if pilihan != "0":
        a, b = minta_dua_angka()
        print(f"Angka yang dimasukkan: {a} dan {b}")
