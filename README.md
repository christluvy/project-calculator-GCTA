# Project Calculator GCTA

## Pendahuluan
Project Calculator GCTA adalah aplikasi kalkulator sederhana yang dibuat untuk membantu pengguna melakukan perhitungan matematika dasar dengan cepat dan akurat. Program ini dikembangkan secara berkelompok sebagai bagian dari mata kuliah CSP1071 dan memanfaatkan Git/GitHub sebagai version control untuk kolaborasi tim.

Fungsi utama program ini adalah menerima input angka dan operator dari pengguna, memprosesnya, lalu menampilkan hasil perhitungan.

## Fitur Utama
(Christ Antou)

## Panduan Instalasi
(Grandy Loindong)

## Panduan Menjalankan
(Pradnya Paramitha)

## Dokumentasi Teknis
(Tessalonicka Intama)

## Daftar Kontributor
| Nama | NIM | Link GitHub | Peran |
|------|-----|-------------|-------|
| [Christ Antou] | [260211060020] | [christluvy](https://github.com/christluvy) | Project Maintainer |

- **Operasi aritmatika dasar**: penjumlahan, pengurangan, perkalian, dan pembagian.
- **Validasi input**: program menolak input selain angka dan memberi pesan kesalahan yang jelas.
- **Penanganan pembagian nol**: program menampilkan peringatan, bukan error atau crash.
- **Perhitungan berulang**: pengguna dapat menghitung kembali tanpa menjalankan ulang program.
- **Tampilan hasil yang jelas**: hasil ditampilkan lengkap dengan operasi yang dilakukan.- **Operasi aritmatika dasar**: penjumlahan, pengurangan, perkalian, dan pembagian.
- **Validasi input**: program menolak input selain angka dan memberi pesan kesalahan yang jelas.
- **Penanganan pembagian nol**: program menampilkan peringatan, bukan error atau crash.
- **Perhitungan berulang**: pengguna dapat menghitung kembali tanpa menjalankan ulang program.
- **Tampilan hasil yang jelas**: hasil ditampilkan lengkap dengan operasi yang dilakukan.
- | [Grandy Loindong] | [260211060128] | [vctionnn](https://github.com/vctionnn) | Anggota |

## Panduan Instalasi

Pastikan [Python 3](https://www.python.org/downloads/) dan [Git](https://git-scm.com/downloads) sudah terpasang di komputer.

1. Clone repositori:
   ```bash
   git clone https://github.com/christluvy/project-calculator-GCTA.git
   ```
2. Masuk ke folder proyek:
   ```bash
   cd project-calculator-GCTA
   ```

## Panduan Menjalankan

1. Jalankan program:
   ```bash
   python main.py
   ```
2. Pilih menu operasi yang muncul di layar.
3. Masukkan angka sesuai petunjuk.
4. Lihat hasil perhitungan yang ditampilkan.

**Ditulis oleh:**
| Nyoman Pradnya Paramitha | 260211060065 | [pradmitha](https://github.com/pradmitha) | Anggota |

### Flowchart Sistem
```mermaid
flowchart TD
    A([Mulai]) --> B[/Input angka pertama, operator, angka kedua/]
    B --> C{Input valid?}
    C -- Tidak --> D[Tampilkan pesan error]
    D --> B
    C -- Ya --> E{Operator?}
    E -- + --> F[Jumlahkan]
    E -- - --> G[Kurangkan]
    E -- x --> H[Kalikan]
    E -- / --> I{Pembagi = 0?}
    I -- Ya --> J[Tampilkan peringatan]
    J --> B
    I -- Tidak --> K[Bagi]
    F --> L[/Tampilkan hasil/]
    G --> L
    H --> L
    K --> L
    L --> M{Hitung lagi?}
    M -- Ya --> B
    M -- Tidak --> N([Selesai])
```

### Penjelasan Alur
1. Program dimulai dan meminta pengguna memasukkan dua angka serta satu operator.
2. Program memeriksa apakah input valid. Jika tidak, pesan error ditampilkan dan pengguna diminta mengulang.
3. Jika valid, program memilih operasi sesuai operator (`+`, `-`, `x`, `/`).
4. Khusus pembagian, program memeriksa apakah pembagi bernilai nol. Jika ya, peringatan ditampilkan.
5. Hasil perhitungan ditampilkan kepada pengguna.
6. Program menanyakan apakah pengguna ingin menghitung lagi. Jika ya, kembali ke langkah 1. Jika tidak, program selesai.

### Struktur Repositori
| File | Fungsi |
|------|--------|
| `[nama_file].py` | Program utama kalkulator |
| `README.md` | Dokumentasi program |
| [Tessa Intama] | [260211060046] | [echaa-99](https://github.com/echaa-99) | Anggota |
