def kali(a, b):
    """Mengembalikan hasil perkalian a dan b."""
    return a * b


def bagi(a, b):
    """Mengembalikan hasil pembagian a dan b.
    Jika b adalah 0, mengembalikan pesan error."""
    if b == 0:
        return "Error: tidak bisa dibagi dengan nol"
    return a / b


if __name__ == "__main__":
    # Bagian ini hanya jalan kalau file dijalankan langsung
    angka1 = float(input("Masukkan angka pertama: "))
    angka2 = float(input("Masukkan angka kedua: "))

    print("Hasil kali :", kali(angka1, angka2))
    print("Hasil bagi :", bagi(angka1, angka2))
