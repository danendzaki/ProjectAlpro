import datetime

# 1. DATA UTAMA (Dictionary & List)

lapangan = {
    "1": {"nama": "Futsal", "siang": 100000, "malam": 150000, "terisi": {}},
    "2": {"nama": "Badminton", "siang": 50000, "malam": 75000, "terisi": {}},
    "3": {"nama": "Basket", "siang": 120000, "malam": 170000, "terisi": {}}
}

daftar_reservasi = []

# 2. FUNGSI-FUNGSI PROGRAM


def tampilkan_lapangan():
    print("\n=== DAFTAR LAPANGAN ===")
    for kode, info in lapangan.items():
        print(f"{kode}. {info['nama']} | Siang: Rp{info['siang']:,}/jam | Malam: Rp{info['malam']:,}/jam")
    print("(Jam buka 08:00 - 22:00 | Malam mulai jam 18:00 | Sewa >= 3 jam diskon 10%)")


def cek_jadwal():
    tampilkan_lapangan()
    kode = input("Pilih nomor lapangan: ")
    if kode not in lapangan:
        print("Lapangan tidak ditemukan!")
        return

    tgl = input("Masukkan tanggal (contoh 27-11-2026): ")
    terisi = lapangan[kode]["terisi"].get(tgl, [])

    print(f"\n--- Jadwal {lapangan[kode]['nama']} ({tgl}) ---")
    for jam in range(8, 22):
        if jam in terisi:
            print(f"Jam {jam:02d}:00 : Penuh")
        else:
            print(f"Jam {jam:02d}:00 : Kosong")


def hitung_total(kode, jam_mulai, durasi):
    total = 0
    for jam in range(jam_mulai, jam_mulai + durasi):
        if jam < 18:
            total += lapangan[kode]["siang"]
        else:
            total += lapangan[kode]["malam"]

    if durasi >= 3:
        total = int(total * 0.9)  # Diskon 10%
    return total


def buat_reservasi():
    tampilkan_lapangan()
    kode = input("\nPilih nomor lapangan: ")
    if kode not in lapangan:
        print("Lapangan tidak ditemukan!")
        return

    nama = input("Nama pemesan: ")
    tgl = input("Tanggal main (contoh 27-11-2026): ")
    jam = int(input("Jam mulai (8 - 21): "))
    durasi = int(input("Durasi sewa (jam): "))

    # Cek jam operasional (08:00 - 22:00)
    if jam < 8 or durasi < 1 or jam + durasi > 22:
        print("Jam atau durasi tidak valid! (Buka jam 08:00 - 22:00)")
        return

    # Buat daftar kosong untuk tanggal baru jika belum ada
    if tgl not in lapangan[kode]["terisi"]:
        lapangan[kode]["terisi"][tgl] = []

    # Cek apakah jam yang diminta sudah terisi
    for j in range(jam, jam + durasi):
        if j in lapangan[kode]["terisi"][tgl]:
            print(f"Maaf, jam {j:02d}:00 di tanggal {tgl} sudah dipesan!")
            return

    # Hitung biaya dan proses pembayaran
    total = hitung_total(kode, jam, durasi)
    print(f"Total yang harus dibayar: Rp{total:,}")
    bayar_teks = input("Masukkan uang bayar: Rp").replace(",", "").replace(".", "").strip()
    if not bayar_teks.isdigit():
        print("Input uang bayar harus angka!")
        return
    bayar = int(bayar_teks)

    if bayar < total:
        print("Uang kurang! Reservasi dibatalkan.")
        return

    # Simpan jam ke jadwal dan catat ke daftar reservasi
    for j in range(jam, jam + durasi):
        lapangan[kode]["terisi"][tgl].append(j)

    daftar_reservasi.append({
        "nama": nama,
        "kode": kode,
        "lapangan": lapangan[kode]["nama"],
        "tgl": tgl,
        "jam": jam,
        "durasi": durasi,
        "total": total
    })

    waktu = datetime.datetime.now().strftime("%d-%m-%Y %H:%M")
    print("\n--- STRUK RESERVASI ---")
    print(f"Waktu   : {waktu}")
    print(f"Pemesan : {nama}")
    print(f"Lapangan: {lapangan[kode]['nama']}")
    print(f"Jadwal  : {tgl}, Jam {jam:02d}:00 ({durasi} jam)")
    print(f"Total   : Rp{total:,}")
    print(f"Bayar   : Rp{bayar:,}")
    print(f"Kembali : Rp{bayar - total:,}")
    print("-----------------------")


def lihat_reservasi():
    print("\n=== DAFTAR RESERVASI ===")
    if len(daftar_reservasi) == 0:
        print("Belum ada reservasi.")
        return

    for i in range(len(daftar_reservasi)):
        r = daftar_reservasi[i]
        print(f"{i + 1}. {r['nama']} | {r['lapangan']} | {r['tgl']} | Jam {r['jam']:02d}:00 ({r['durasi']} jam) | Rp{r['total']:,}")


def batalkan_reservasi():
    lihat_reservasi()
    if len(daftar_reservasi) == 0:
        return

    nomor = int(input("Pilih nomor reservasi yang dibatalkan: ")) - 1
    if nomor < 0 or nomor >= len(daftar_reservasi):
        print("Nomor tidak valid!")
        return

    r = daftar_reservasi.pop(nomor)
    for j in range(r["jam"], r["jam"] + r["durasi"]):
        lapangan[r["kode"]]["terisi"][r["tgl"]].remove(j)

    print(f"Reservasi atas nama {r['nama']} berhasil dibatalkan.")


# ==========================================================
# 3. PROGRAM UTAMA (While Loop)
# ==========================================================

while True:
    print("\n=== MENU GOR OLAHRAGA ===")
    print("1. Cek Jadwal Lapangan")
    print("2. Buat Reservasi")
    print("3. Lihat Daftar Reservasi")
    print("4. Batalkan Reservasi")
    print("5. Keluar")
    pilih = input("Pilih menu (1-5): ")

    if pilih == "1":
        cek_jadwal()
    elif pilih == "2":
        buat_reservasi()
    elif pilih == "3":
        lihat_reservasi()
    elif pilih == "4":
        batalkan_reservasi()
    elif pilih == "5":
        print("Terima kasih!")
        break
    else:
        print("Pilihan tidak valid!")

print("hello world")