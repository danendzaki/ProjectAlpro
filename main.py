import datetime

# 1. DATA UTAMA (Dictionary & List)
lapangan = {
    "1": {"nama": "Futsal", "tarif": 100000, "terisi": {}},
    "2": {"nama": "Badminton", "tarif": 50000, "terisi": {}},
    "3": {"nama": "Basket", "tarif": 120000, "terisi": {}}
}
daftar_reservasi = []


# 2. FUNGSI-FUNGSI PROGRAM
def pilih_lapangan():
    print("\n=== DAFTAR LAPANGAN ===")
    for kode, info in lapangan.items():
        print(f"{kode}. {info['nama']} - Rp{info['tarif']:,}/jam")
    print("(Buka 08:00-22:00 | Sewa >= 3 jam diskon 10%)")


    kode = input("Pilih nomor lapangan: ")
    if kode not in lapangan:
        print("Lapangan tidak ditemukan!")
        return ""
    return kode


def cek_jadwal():
    kode = pilih_lapangan()
    if kode == "":
        return

    tgl = input("Tanggal (contoh 27-11-2026): ")
    terisi = lapangan[kode]["terisi"].get(tgl, [])

    print(f"\n--- Jadwal {lapangan[kode]['nama']} ({tgl}) ---")
    for jam in range(8, 22):
        if jam in terisi:
            print(f"Jam {jam:02d}:00 : Penuh")
        else:
            print(f"Jam {jam:02d}:00 : Kosong")


def hitung_total(kode, durasi):
    total = lapangan[kode]["tarif"] * durasi
    if durasi >= 3:
        total = int(total * 0.9)  # Diskon 10%
    return total


def buat_reservasi():
    kode = pilih_lapangan()
    if kode == "":
        return

    nama = input("Nama pemesan: ")
    tgl = input("Tanggal main (contoh 27-11-2026): ")
    jam = int(input("Jam mulai (8 - 21): "))
    durasi = int(input("Durasi sewa (jam): "))

    if jam < 8 or durasi < 1 or jam + durasi > 22:
        print("Jam atau durasi tidak valid! (Buka 08:00 - 22:00)")
        return

    if tgl not in lapangan[kode]["terisi"]:
        lapangan[kode]["terisi"][tgl] = []
    jadwal = lapangan[kode]["terisi"][tgl]

    for j in range(jam, jam + durasi):
        if j in jadwal:
            print(f"Maaf, jam {j:02d}:00 tanggal {tgl} sudah dipesan!")
            return


    total = hitung_total(kode, durasi)
    print(f"Total bayar: Rp{total:,}")
    bayar_teks = input("Uang bayar: Rp").replace(",", "").replace(".", "").strip()

    if not bayar_teks.isdigit():
        print("Input uang bayar harus angka!")
        return
    bayar = int(bayar_teks)

    if bayar < total:
        print("Uang kurang! Reservasi dibatalkan.")
        return

    for j in range(jam, jam + durasi):
        jadwal.append(j)

    daftar_reservasi.append({
        "nama": nama, "kode": kode, "lapangan": lapangan[kode]["nama"],
        "tgl": tgl, "jam": jam, "durasi": durasi, "total": total
    })

    waktu = datetime.datetime.now().strftime("%d-%m-%Y %H:%M")
    print(f"\n--- STRUK RESERVASI ({waktu}) ---")
    print(f"{nama} | {lapangan[kode]['nama']} | {tgl} Jam {jam:02d}:00 ({durasi} jam)")
    print(f"Total: Rp{total:,} | Bayar: Rp{bayar:,} | Kembali: Rp{bayar - total:,}")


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

    nomor = int(input("Nomor reservasi yang dibatalkan: ")) - 1
    if nomor < 0 or nomor >= len(daftar_reservasi):
        print("Nomor tidak valid!")
        return

    r = daftar_reservasi.pop(nomor)
    for j in range(r["jam"], r["jam"] + r["durasi"]):
        lapangan[r["kode"]]["terisi"][r["tgl"]].remove(j)
    print(f"Reservasi {r['nama']} berhasil dibatalkan.")


# 3. PROGRAM UTAMA (While Loop)

print("\n" + "=" * 30)
print("SELAMAT DATANG DI GOR ANGKASA")
print("=" * 30)

while True:
    print("\n=== MENU GOR OLAHRAGA ===")
    print("1. Cek Jadwal\n2. Buat Reservasi\n3. Lihat Reservasi\n4. Batalkan Reservasi\n5. Keluar")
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
        print("\n" + "=" * 71)
        print("Terimakasih telah menggunakan layanan GOR ANGKASA! Sampai jumpa kembali.")
        print("=" * 71)
        break
    else:
        print("Pilihan tidak valid!")
