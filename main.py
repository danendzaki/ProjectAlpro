import datetime

lapangan = {
    "1": {"nama": "Futsal", "tarif": 100000, "terisi": {}},
    "2": {"nama": "Badminton", "tarif": 50000, "terisi": {}},
    "3": {"nama": "Basket", "tarif": 120000, "terisi": {}},
}

daftar_reservasi = []

def pilih_lapangan():
    print("\n==== DAFTAR LAPANGAN ====")
    for kode, info in lapangan.items():
        print(f"{kode}. {info['nama']} - Rp{info['tarif']:,}/jam")
    print("(Buka 08:00 - 22:00 | Sewa lebih dari sama dengan 3 jam mendapat diskon 10%)")
    
    kode = input("Pilih nomor lapangan: ")
    if kode not in lapangan:
        print("Lapangan tidak ditemukan!")
        return ""
    return kode

def cek_jadwal():
    kode = pilih_lapangan()
    if kode == "":
        return
    
    tgl = input("Tanggal (contoh 12-12-2026): ")
    terisi = lapangan[kode]["terisi"].get(tgl, [])

    print(f"\n---- Jadwal {lapangan[kode]['nama']} ({tgl}) ---")
    for jam in range(8, 22):
        if jam in terisi:
            print(f"jam {jam:02d}:00 : Telah dipesan!")
        else:
            print(f"Jam {jam:02d}:00 : Kosong") 
            
def hitung_total(kode, durasi):
    total =  lapangan[kode]["tarif"] * durasi
    if durasi >= 3:
        total = int(total * 0.9)
    return total 

def buat_reservasi():
    kode = pilih_lapangan()
    if kode == "":
        return
    
    nama = input("Nama Pemesan: ").strip()
    tgl = input("Masukkan Tanggal main (contoh 12-12-2026: )").strip()
    if nama == "" or tgl == "":
        print("Nama dan tanggal tidak boleh kosong")
        return
    
    try:
        jam = int(input("Jam mulai (8 - 21): "))
        durasi = int(input("Durasi sewa (jam): "))
    except ValueError:
        print("Jam harus berupa angka")
        return
    
    if jam < 8 or durasi < 1 or jam + durasi > 22:
        print("jam atau durasi tidak valid!")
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
    
    try:
        bayar_teks = input("Masukkan uang pembayaran: Rp").replace(",","").replace(".","").strip()
    except ValueError:
        print("input harus berupa angka")
        return
    
    if not bayar_teks.isdigit():
        print("input uang bayar harus angka!")
        return
    bayar = int(bayar_teks)
    
    if bayar < total:
        print("Uang kurang! reservasi dibatalkan.")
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
    print(f"Total: Rp{total:,} | Bayar: Rp{bayar:,} | Kembalian: Rp{bayar - total:,}")
    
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
    
    try:
        nomor = int(input("Nomor reservasi yang dibatalkan: ")) - 1
    except ValueError:
        print("Nomor harus berupa angka")
        return
    
    if nomor < 0 or nomor >= len(daftar_reservasi):
        print("Nomor tidak valid!")
        return
    
    r = daftar_reservasi.pop(nomor)
    for j in range(r["jam"], r["jam"] + r["durasi"]):
        lapangan[r["kode"]]["terisi"][r["tgl"]].remove(j)
    print(f"Reservasi {r['nama']} berhasil dibatalkan.")
    
    
print("\n" + "=" * 30)
print("SELAMAT DATANG DI GOR ANGKASA")
print("=" * 30)

while True:
    print("\n==== MENU GOR ANGKASA ====")
    print("1. Cek Jadwal\n2. Buat Reservasi\n3. Lihat reservasi\n4. Batalkan reservasi\n5. Keluar")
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
        print("\n" + "=" * 72)
        print("Terimakasih telah menggunakan layanan GOR ANGKASA! Sampai jumpa kembali.")
        print("=" * 72)
        break
    else:
        print("Pilihan tidakk valid!")
        