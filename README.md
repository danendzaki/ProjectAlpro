# Sistem Reservasi & Sewa Lapangan Olahraga

Aplikasi kasir dan manajemen reservasi lapangan olahraga berbasis terminal (CLI) yang dibangun menggunakan Python.

## Fitur Utama

- **Cek Lapangan & Jadwal** — Menampilkan daftar lapangan serta ketersediaan jam operasional (`08:00 - 22:00`) berdasarkan tanggal tertentu.
- **Reservasi & Validasi Bentrok** — Memproses pemesanan baru dengan pengecekan otomatis agar jadwal pada tanggal dan jam yang sama tidak bentrok.
- **Perhitungan Tarif & Diskon Otomatis** — Memisahkan tarif siang (`08:00 - 17:59`) dan tarif malam (`18:00 - 21:59`), serta memberikan diskon 10% untuk sewa minimal 3 jam.
- **Cetak Struk & Riwayat Transaksi** — Mencatat setiap transaksi lengkap dengan kode booking otomatis (`RES001`, dst.) dan menghitung total pemasukan.
- **Pembatalan Reservasi** — Menghapus transaksi berdasarkan kode booking dan mengosongkan kembali slot jam yang sebelumnya terpakai.

## Cara Menjalankan

1. Pastikan **Python 3** sudah terpasang di komputer Anda.
2. Clone repositori ini:
   ```bash
   git clone https://github.com/username-anda/xxxxx-xxxxxxx-xxxxx.git
   cd xxxx-xxxxxxx-xxxxx
   ```
3. Jalankan program:
   ```bash
   python main.py
   ```

## Struktur Proyek

```text
sistem-reservasi-lapangan/
├── main.py       # Logika utama aplikasi, struktur data, dan menu interaktif
└── README.md     # Dokumentasi proyek
```
