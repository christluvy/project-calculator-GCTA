def tambah(a, b):
    """Mengembalikan hasil penjumlahan a dan b."""
    return a + b


def kurang(a, b):
    """Mengembalikan hasil pengurangan a dan b."""
    return a - b


if __name__ == "__main__":
    # Bagian ini hanya jalan kalau file dijalankan langsung
    angka1 = float(input("Masukkan angka pertama: "))
    angka2 = float(input("Masukkan angka kedua: "))

    print("Hasil tambah :", tambah(angka1, angka2))
    print("Hasil kurang :", kurang(angka1, angka2))