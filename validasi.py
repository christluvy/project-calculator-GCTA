OPERATOR_VALID = ["+", "-", "*", "/"]

def validasi_angka(teks):
    """Ubah teks menjadi angka. Lempar ValueError jika tidak valid."""
    teks = teks.strip().replace(",", ".")  # dukung koma desimal
    if teks == "":
        raise ValueError("Input tidak boleh kosong.")
    try:
        return float(teks)
    except ValueError:
        raise ValueError(f"'{teks}' bukan angka yang valid.")

def validasi_operator(op):
    op = op.strip()
    if op not in OPERATOR_VALID:
        raise ValueError(f"Operator '{op}' tidak dikenal. Gunakan: + - * /")
    return op

def validasi_pembagian(op, angka2):
    if op == "/" and angka2 == 0:
        raise ValueError("Tidak bisa membagi dengan nol.")