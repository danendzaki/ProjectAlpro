 # ============================================================
# ARENAKU - Sistem Reservasi & Sewa Lapangan Olahraga
# Program CLI menggunakan Python 3 dan library bawaan.
# ============================================================

from datetime import datetime, date, time, timedelta


# ----------------------- DATA AWAL ---------------------------

# List berisi dictionary untuk menyimpan informasi setiap lapangan.
daftar_lapangan = [
    {"id": 1, "nama": "Futsal A", "jenis": "Futsal",
     "tarif": 120000, "fasilitas": ["Rumput sintetis", "Lampu", "Ruang ganti"]},
    {"id": 2, "nama": "Futsal B", "jenis": "Futsal",
     "tarif": 100000, "fasilitas": ["Rumput sintetis", "Area parkir"]},
    {"id": 3, "nama": "Badminton 1", "jenis": "Badminton",
     "tarif": 50000, "fasilitas": ["Lantai vinyl", "Lampu", "Tribun kecil"]},
    {"id": 4, "nama": "Basket Outdoor", "jenis": "Basket",
     "tarif": 90000, "fasilitas": ["Ring standar", "Area duduk"]},
    {"id": 5, "nama": "Voli Pasir", "jenis": "Voli",
     "tarif": 80000, "fasilitas": ["Lapangan pasir", "Kamar bilas"]},
]

# Dictionary perlengkapan: nama perlengkapan sebagai kunci dan harga sebagai nilai.
daftar_perlengkapan = {
    "bola": 15000,
    "rompi": 10000,
    "raket": 20000,
    "shuttlecock": 12000
}

# Dictionary voucher: kode voucher sebagai kunci dan persentase diskon sebagai nilai.
daftar_voucher = {
    "HEMAT10": 10,
    "MAHASISWA15": 15,
    "GAJIAN20": 20
}

# Data member contoh. Total transaksi merupakan akumulasi belanja yang sudah dibayar.
data_member = {
    "Andi": {"poin": 120, "total_transaksi": 650000, "level": "Silver"},
    "Sinta": {"poin": 250, "total_transaksi": 1750000, "level": "Gold"}
}

# List ini akan menampung semua reservasi selama program berjalan.
daftar_reservasi = []

PIN_ADMIN = "1234"
JAM_BUKA = 8
JAM_TUTUP = 22


# ----------------------- FUNGSI UMUM -------------------------

def format_rupiah(angka):
    # Mengubah angka menjadi format mata uang Rupiah.
    return "Rp{:,.0f}".format(angka).replace(",", ".")


def input_angka(pesan, minimum=None, maksimum=None):
    # Meminta input angka dan mengulang jika input tidak sesuai.
    while True:
        try:
            nilai = int(input(pesan))
            if minimum is not None and nilai < minimum:
                print(f"❌ Angka minimal adalah {minimum}.")
            elif maksimum is not None and nilai > maksimum:
                print(f"❌ Angka maksimal adalah {maksimum}.")
            else:
                return nilai
        except ValueError:
            print("❌ Input harus berupa angka bulat. Coba lagi.")


def input_tanggal(pesan):
    # Memvalidasi tanggal dengan format DD-MM-YYYY.
    while True:
        teks = input(pesan).strip()
        try:
            tanggal = datetime.strptime(teks, "%d-%m-%Y").date()
            if tanggal < date.today():
                print("❌ Tanggal tidak boleh sudah lewat.")
            else:
                return tanggal
        except ValueError:
            print("❌ Format tanggal salah. Gunakan DD-MM-YYYY, contoh 25-12-2026.")


def input_jam(pesan):
    # Memvalidasi jam dengan format HH:MM.
    while True:
        teks = input(pesan).strip()
        try:
            jam = datetime.strptime(teks, "%H:%M").time()
            if jam.minute != 0:
                print("❌ Jam harus tepat pada pergantian jam, contoh 18:00.")
            elif jam.hour < JAM_BUKA or jam.hour >= JAM_TUTUP:
                print(f"❌ Jam mulai harus antara 08:00 sampai 21:00.")
            else:
                return jam
        except ValueError:
            print("❌ Format jam salah. Gunakan HH:MM, contoh 18:00.")


def tampilkan_banner():
    # Menampilkan judul aplikasi.
    print("\n" + "=" * 58)
    print(r"   _    ____  _____ _   _   _  __ _   _")
    print(r"  / \  |  _ \| ____| \ | | | |/ /| | | |")
    print(r" / _ \ | |_) |  _| |  \| | | ' / | | | |")
    print(r"/ ___ \|  _ <| |___| |\  | | . \ | |_| |")
    print(r"/_/   \_\_| \_\_____|_| \_| |_|\_\ \___/")
    print("       SISTEM RESERVASI & SEWA LAPANGAN")
    print("=" * 58)


def cari_lapangan(id_lapangan):
    # Mencari data lapangan berdasarkan ID.
    for lapangan in daftar_lapangan:
        if lapangan["id"] == id_lapangan:
            return lapangan
    return None


def cari_reservasi(kode):
    # Mencari reservasi berdasarkan kode booking.
    for reservasi in daftar_reservasi:
        if reservasi["kode"].lower() == kode.lower():
            return reservasi
    return None


def buat_kode_booking():
    # Membuat kode booking berurutan, misalnya ARN-001.
    nomor = len(daftar_reservasi) + 1
    return f"ARN-{nomor:03d}"


def cek_level_member(nama):
    # Menentukan level member berdasarkan akumulasi transaksi.
    if nama not in data_member:
        data_member[nama] = {
            "poin": 0,
            "total_transaksi": 0,
            "level": "Bronze"
        }

    member = data_member[nama]
    if member["total_transaksi"] > 1500000:
        member["level"] = "Gold"
    elif member["total_transaksi"] > 500000:
        member["level"] = "Silver"
    else:
        member["level"] = "Bronze"

    return member


# ----------------------- INFORMASI LAPANGAN ------------------

def tampilkan_lapangan():
    # Menampilkan semua lapangan, tarif, jenis olahraga, dan fasilitasnya.
    print("\n" + "-" * 58)
    print("DAFTAR LAPANGAN ARENAKU")
    print("-" * 58)
    for lapangan in daftar_lapangan:
        print(f'ID {lapangan["id"]} | {lapangan["nama"]} ({lapangan["jenis"]})')
        print(f'  Tarif : {format_rupiah(lapangan["tarif"])}/jam')
        print(f'  Fasilitas: {", ".join(lapangan["fasilitas"])}')
    print("-" * 58)


def cek_bentrok(id_lapangan, tanggal, jam_mulai, durasi):
    # Mengecek apakah waktu yang diminta bertabrakan dengan reservasi aktif.
    mulai_baru = jam_mulai.hour
    selesai_baru = mulai_baru + durasi

    for reservasi in daftar_reservasi:
        if (reservasi["id_lapangan"] == id_lapangan
                and reservasi["tanggal"] == tanggal
                and reservasi["status"] != "Dibatalkan"):
            mulai_lama = reservasi["jam_mulai"].hour
            selesai_lama = mulai_lama + reservasi["durasi"]

            # Dua jadwal bentrok jika waktu mulai salah satunya sebelum waktu selesai lainnya.
            if mulai_baru < selesai_lama and mulai_lama < selesai_baru:
                return True
    return False


def tampilkan_jadwal():
    # Menampilkan slot per jam dari pukul 08.00 sampai 22.00 untuk tanggal pilihan.
    tanggal = input_tanggal("Masukkan tanggal jadwal (DD-MM-YYYY): ")
    print(f"\nJADWAL LAPANGAN - {tanggal.strftime('%d-%m-%Y')}")
    print("Keterangan: [ ] Tersedia | [X] Terisi")
    print("-" * 58)

    for lapangan in daftar_lapangan:
        print(f'\n{lapangan["nama"]}')
        for jam in range(JAM_BUKA, JAM_TUTUP):
            terisi = False
            for reservasi in daftar_reservasi:
                if (reservasi["id_lapangan"] == lapangan["id"]
                        and reservasi["tanggal"] == tanggal
                        and reservasi["status"] != "Dibatalkan"):
                    awal = reservasi["jam_mulai"].hour
                    akhir = awal + reservasi["durasi"]
                    if awal <= jam < akhir:
                        terisi = True
                        break

            tanda = "[X]" if terisi else "[ ]"
            print(f"{jam:02d}:00 {tanda}", end="   ")
            if (jam - JAM_BUKA + 1) % 4 == 0:
                print()
        print("\n" + "-" * 58)


# ----------------------- PERHITUNGAN RESERVASI ---------------

def hitung_total(lapangan, tanggal, jam_mulai, durasi, perlengkapan,
                 diskon_poin=0, diskon_voucher=0, member=None):
    # Menghitung biaya sewa dan semua potongan secara bertahap agar transparan.
    tarif_dasar = lapangan["tarif"] * durasi

    # Tarif tambahan jam sibuk dihitung dari tarif dasar lapangan.
    if jam_mulai.hour >= 18:
        tambahan_sibuk = tarif_dasar * 0.25
    else:
        tambahan_sibuk = 0

    # Tarif akhir pekan mendapat tambahan 10 persen dari tarif dasar.
    if tanggal.weekday() >= 5:
        tambahan_akhir_pekan = tarif_dasar * 0.10
    else:
        tambahan_akhir_pekan = 0

    biaya_perlengkapan = sum(daftar_perlengkapan[nama] * jumlah
                             for nama, jumlah in perlengkapan.items())

    # Member Gold mendapat satu item perlengkapan gratis jika menyewa perlengkapan.
    gratis_gold = 0
    item_gratis = None
    if member and member["level"] == "Gold" and perlengkapan:
        item_gratis = min(perlengkapan, key=lambda nama: daftar_perlengkapan[nama])
        gratis_gold = daftar_perlengkapan[item_gratis]
        biaya_perlengkapan -= gratis_gold

    subtotal_sewa = tarif_dasar + tambahan_sibuk + tambahan_akhir_pekan

    # Diskon durasi berlaku untuk tarif dasar lapangan.
    if durasi == 3:
        diskon_durasi = tarif_dasar * 0.10
    elif durasi == 4:
        diskon_durasi = tarif_dasar * 0.15
    else:
        diskon_durasi = 0

    # Diskon member dihitung setelah diskon durasi, pada komponen sewa lapangan.
    dasar_setelah_durasi = subtotal_sewa - diskon_durasi
    if member and member["level"] == "Gold":
        diskon_member = dasar_setelah_durasi * 0.10
    elif member and member["level"] == "Silver":
        diskon_member = dasar_setelah_durasi * 0.05
    else:
        diskon_member = 0

    total_sewa_setelah_diskon = dasar_setelah_durasi - diskon_member
    subtotal_sebelum_voucher = total_sewa_setelah_diskon + biaya_perlengkapan

    # Voucher diterapkan pada subtotal setelah diskon durasi dan member.
    potongan_voucher = subtotal_sebelum_voucher * (diskon_voucher / 100)
    total_setelah_voucher = subtotal_sebelum_voucher - potongan_voucher

    # Potongan poin diterapkan terakhir dan tidak boleh membuat total negatif.
    total_bayar = max(0, total_setelah_voucher - diskon_poin)

    return {
        "tarif_dasar": tarif_dasar,
        "tambahan_sibuk": tambahan_sibuk,
        "tambahan_akhir_pekan": tambahan_akhir_pekan,
        "biaya_perlengkapan_awal": sum(
            daftar_perlengkapan[nama] * jumlah
            for nama, jumlah in perlengkapan.items()
        ),
        "gratis_gold": gratis_gold,
        "item_gratis": item_gratis,
        "biaya_perlengkapan": biaya_perlengkapan,
        "diskon_durasi": diskon_durasi,
        "diskon_member": diskon_member,
        "diskon_voucher": potongan_voucher,
        "diskon_poin": diskon_poin,
        "total": total_bayar
    }


def pakai_voucher():
    # Memeriksa kode voucher. Kode tidak valid tidak mendapat diskon.
    kode = input("Masukkan kode voucher (tekan Enter jika tidak ada): ").strip().upper()
    if kode == "":
        return "", 0
    elif kode in daftar_voucher:
        persen = daftar_voucher[kode]
        print(f"✅ Voucher {kode} berhasil digunakan: diskon {persen}%.")
        return kode, persen
    else:
        print("❌ Kode voucher tidak valid. Reservasi dilanjutkan tanpa voucher.")
        return "", 0


def cetak_struk(reservasi):
    # Menampilkan rincian pesanan dan seluruh komponen biaya.
    print("\n" + "=" * 58)
    print("                    STRUK ARENAKU")
    print("=" * 58)
    print(f'Kode booking : {reservasi["kode"]}')
    print(f'Nama         : {reservasi["nama"]}')
    print(f'Lapangan     : {reservasi["nama_lapangan"]}')
    print(f'Tanggal      : {reservasi["tanggal"].strftime("%d-%m-%Y")}')
    jam_awal = reservasi["jam_mulai"].strftime("%H:%M")
    jam_akhir = (datetime.combine(reservasi["tanggal"], reservasi["jam_mulai"])
                 + timedelta(hours=reservasi["durasi"])).strftime("%H:%M")
    print(f'Waktu        : {jam_awal} - {jam_akhir} ({reservasi["durasi"]} jam)')
    print("-" * 58)
    print(f'Tarif dasar lapangan       : {format_rupiah(reservasi["rincian"]["tarif_dasar"])}')
    print(f'Tambahan jam sibuk         : {format_rupiah(reservasi["rincian"]["tambahan_sibuk"])}')
    print(f'Tambahan akhir pekan       : {format_rupiah(reservasi["rincian"]["tambahan_akhir_pekan"])}')

    print("Perlengkapan:")
    if reservasi["perlengkapan"]:
        for nama, jumlah in reservasi["perlengkapan"].items():
            harga = daftar_perlengkapan[nama] * jumlah
            if reservasi["rincian"]["item_gratis"] == nama:
                harga -= reservasi["rincian"]["gratis_gold"]
            print(f"  - {nama.title()} x{jumlah}: {format_rupiah(harga)}")
    else:
        print("  - Tidak ada")

    if reservasi["rincian"]["item_gratis"]:
        print(f'  Gratis member Gold: 1 {reservasi["rincian"]["item_gratis"]}')
    print("-" * 58)
    print(f'Diskon durasi             : -{format_rupiah(reservasi["rincian"]["diskon_durasi"])}')
    print(f'Diskon member             : -{format_rupiah(reservasi["rincian"]["diskon_member"])}')
    print(f'Diskon voucher {reservasi["voucher"] or "-":<12}: -{format_rupiah(reservasi["rincian"]["diskon_voucher"])}')
    print(f'Potongan poin             : -{format_rupiah(reservasi["rincian"]["diskon_poin"])}')
    print("-" * 58)
    print(f'TOTAL BAYAR               : {format_rupiah(reservasi["total_bayar"])}')
    print(f'Status                    : {reservasi["status"]}')
    print("=" * 58)


def buat_reservasi():
    # Mengumpulkan data pelanggan, memvalidasi jadwal, lalu menyimpan reservasi.
    print("\n--- BUAT RESERVASI ---")
    nama = input("Nama pelanggan: ").strip().title()
    if not nama:
        print("❌ Nama tidak boleh kosong.")
        return

    tampilkan_lapangan()
    id_lapangan = input_angka("Pilih ID lapangan: ", 1)
    lapangan = cari_lapangan(id_lapangan)
    if lapangan is None:
        print("❌ ID lapangan tidak ditemukan.")
        return

    tanggal = input_tanggal("Tanggal bermain (DD-MM-YYYY): ")
    jam_mulai = input_jam("Jam mulai (08:00-21:00): ")
    durasi = input_angka("Durasi sewa (1-4 jam): ", 1, 4)

    # Memastikan waktu selesai tidak melewati jam tutup.
    jam_selesai = jam_mulai.hour + durasi
    if jam_selesai > JAM_TUTUP:
        print("❌ Reservasi melewati jam operasional (maksimal selesai 22:00).")
        return
    elif cek_bentrok(id_lapangan, tanggal, jam_mulai, durasi):
        print("❌ Jadwal bentrok. Silakan pilih jam atau tanggal lain.")
        return

    # Memilih perlengkapan tambahan.
    perlengkapan = {}
    print("\nDaftar perlengkapan:")
    for nama_barang, harga in daftar_perlengkapan.items():
        print(f"- {nama_barang.title()}: {format_rupiah(harga)}")
    while True:
        pilihan = input("Nama perlengkapan (Enter untuk selesai): ").strip().lower()
        if pilihan == "":
            break
        elif pilihan in daftar_perlengkapan:
            jumlah = input_angka(f"Jumlah {pilihan}: ", 1, 10)
            perlengkapan[pilihan] = perlengkapan.get(pilihan, 0) + jumlah
        else:
            print("❌ Perlengkapan tidak tersedia.")

    # Membuat atau mengambil data member pelanggan.
    member = cek_level_member(nama)
    print(f'\nMember {nama}: {member["level"]} | Poin: {member["poin"]}')

    # Voucher dipilih sebelum penukaran poin agar nilai maksimal poin bisa dihitung.
    kode_voucher, persen_voucher = pakai_voucher()
    rincian_awal = hitung_total(
        lapangan, tanggal, jam_mulai, durasi, perlengkapan,
        0, persen_voucher, member
    )

    # Setiap 100 poin bernilai Rp20.000; poin yang ditukar dibatasi agar total tidak negatif.
    diskon_poin = 0
    blok_poin_maksimal = min(member["poin"] // 100,
                             int(rincian_awal["total"] // 20000))
    if blok_poin_maksimal > 0:
        jawaban = input("Tukar poin? (y/n): ").strip().lower()
        if jawaban == "y":
            diskon_poin = blok_poin_maksimal * 20000
            member["poin"] -= blok_poin_maksimal * 100
            print(f"✅ {blok_poin_maksimal * 100} poin ditukar menjadi potongan {format_rupiah(diskon_poin)}.")
        elif jawaban == "n":
            print("Poin tidak digunakan.")
        else:
            print("Pilihan tidak dikenali. Poin tidak digunakan.")

    rincian = hitung_total(
        lapangan, tanggal, jam_mulai, durasi, perlengkapan,
        diskon_poin, persen_voucher, member
    )

    # Menyimpan reservasi dan transaksi ke dalam list/dictionary.
    kode_booking = buat_kode_booking()
    reservasi = {
        "kode": kode_booking,
        "nama": nama,
        "id_lapangan": id_lapangan,
        "nama_lapangan": lapangan["nama"],
        "tanggal": tanggal,
        "jam_mulai": jam_mulai,
        "durasi": durasi,
        "perlengkapan": perlengkapan,
        "voucher": kode_voucher,
        "rincian": rincian,
        "total_bayar": rincian["total"],
        "status": "Dipesan",
        "refund": 0
    }
    daftar_reservasi.append(reservasi)

    # Poin baru dihitung dari jumlah uang yang benar-benar dibayarkan.
    poin_didapat = int(rincian["total"] // 10000)
    member["poin"] += poin_didapat
    member["total_transaksi"] += rincian["total"]
    cek_level_member(nama)

    reservasi["poin_didapat"] = poin_didapat
    cetak_struk(reservasi)
    print(f"🎉 Kamu mendapatkan {poin_didapat} poin loyalitas.")
    print(f'Level member saat ini: {member["level"]}')


# ----------------------- MENU PELANGGAN ----------------------

def lihat_reservasi_saya():
    # Menampilkan reservasi milik pelanggan berdasarkan nama atau kode booking.
    kata_kunci = input("Masukkan nama pelanggan atau kode booking: ").strip().lower()
    ditemukan = False
    for reservasi in daftar_reservasi:
        if (kata_kunci == reservasi["nama"].lower()
                or kata_kunci == reservasi["kode"].lower()):
            cetak_struk(reservasi)
            ditemukan = True
    if not ditemukan:
        print("❌ Reservasi tidak ditemukan.")


def batalkan_reservasi():
    # Membatalkan reservasi dan menghitung pengembalian dana sesuai waktu bermain.
    kode = input("Masukkan kode booking yang akan dibatalkan: ").strip()
    reservasi = cari_reservasi(kode)

    if reservasi is None:
        print("❌ Kode booking tidak ditemukan.")
    elif reservasi["status"] == "Dibatalkan":
        print("❌ Reservasi ini sudah pernah dibatalkan.")
    else:
        waktu_main = datetime.combine(reservasi["tanggal"], reservasi["jam_mulai"])
        sekarang = datetime.now()
        selisih = waktu_main - sekarang

        if selisih.total_seconds() <= 0:
            print("❌ Reservasi yang sudah mulai atau lewat tidak dapat dibatalkan.")
        elif reservasi["tanggal"] == date.today():
            persen_refund = 0
        elif selisih > timedelta(hours=24):
            persen_refund = 100
        else:
            persen_refund = 50

        if selisih.total_seconds() > 0:
            refund = reservasi["total_bayar"] * persen_refund / 100
            reservasi["refund"] = refund
            reservasi["status"] = "Dibatalkan"
            print(f"✅ Reservasi {kode} berhasil dibatalkan.")
            print(f"Persentase refund: {persen_refund}%")
            print(f"Dana dikembalikan: {format_rupiah(refund)}")
            print(f'Dana yang menjadi pendapatan: {format_rupiah(reservasi["total_bayar"] - refund)}')


def cek_status_member():
    # Menampilkan level, akumulasi transaksi, dan poin pelanggan.
    nama = input("Masukkan nama member: ").strip().title()
    if nama in data_member:
        member = cek_level_member(nama)
        print("\n--- STATUS MEMBER ---")
        print(f"Nama             : {nama}")
        print(f'Level            : {member["level"]}')
        print(f'Poin             : {member["poin"]}')
        print(f'Total transaksi  : {format_rupiah(member["total_transaksi"])}')
        print("Penukaran poin   : 100 poin = potongan Rp20.000")
    else:
        print("Member belum terdaftar. Member akan dibuat saat reservasi pertama.")


def menu_pelanggan():
    # Menjalankan pilihan fitur pelanggan.
    while True:
        print("\n" + "-" * 42)
        print("             MENU PELANGGAN")
        print("-" * 42)
        print("1. Lihat lapangan & fasilitas")
        print("2. Cek jadwal visual")
        print("3. Buat reservasi")
        print("4. Lihat reservasi saya")
        print("5. Batalkan reservasi")
        print("6. Cek status member & poin")
        print("7. Mode Admin")
        print("8. Keluar")
        print("-" * 42)

        pilihan = input_angka("Pilih menu (1-8): ", 1, 8)
        if pilihan == 1:
            tampilkan_lapangan()
        elif pilihan == 2:
            tampilkan_jadwal()
        elif pilihan == 3:
            buat_reservasi()
        elif pilihan == 4:
            lihat_reservasi_saya()
        elif pilihan == 5:
            batalkan_reservasi()
        elif pilihan == 6:
            cek_status_member()
        elif pilihan == 7:
            menu_admin()
        elif pilihan == 8:
            print("Terima kasih telah menggunakan ArenaKu. Sampai jumpa!")
            break


# ----------------------- MENU ADMIN --------------------------

def laporan_pendapatan():
    # Menghitung pendapatan bersih setelah memperhitungkan refund pembatalan.
    total_pendapatan = 0
    pendapatan_lapangan = {}
    jumlah_pesanan_lapangan = {}

    for lapangan in daftar_lapangan:
        pendapatan_lapangan[lapangan["nama"]] = 0
        jumlah_pesanan_lapangan[lapangan["nama"]] = 0

    for reservasi in daftar_reservasi:
        pendapatan_bersih = reservasi["total_bayar"] - reservasi["refund"]
        total_pendapatan += pendapatan_bersih
        nama_lapangan = reservasi["nama_lapangan"]
        pendapatan_lapangan[nama_lapangan] += pendapatan_bersih

        # Reservasi yang dibatalkan tidak dihitung sebagai lapangan terlaris.
        if reservasi["status"] != "Dibatalkan":
            jumlah_pesanan_lapangan[nama_lapangan] += 1

    print("\n--- LAPORAN PENDAPATAN ---")
    print(f"Total pendapatan bersih: {format_rupiah(total_pendapatan)}")
    print("Pendapatan per lapangan:")
    for nama, pendapatan in pendapatan_lapangan.items():
        print(f"- {nama}: {format_rupiah(pendapatan)}")

    if sum(jumlah_pesanan_lapangan.values()) == 0:
        print("Lapangan terlaris: Belum ada reservasi aktif.")
    else:
        terlaris = max(jumlah_pesanan_lapangan, key=jumlah_pesanan_lapangan.get)
        print(f"Lapangan terlaris: {terlaris} "
              f"({jumlah_pesanan_lapangan[terlaris]} reservasi aktif)")


def tambah_lapangan():
    # Menambahkan data lapangan baru ke dalam list daftar_lapangan.
    print("\n--- TAMBAH LAPANGAN ---")
    nama = input("Nama lapangan: ").strip()
    jenis = input("Jenis olahraga: ").strip()
    if not nama or not jenis:
        print("❌ Nama dan jenis olahraga tidak boleh kosong.")
        return

    tarif = input_angka("Tarif per jam (angka): ", 1)
    fasilitas_teks = input("Fasilitas (pisahkan dengan koma): ").strip()
    fasilitas = [item.strip() for item in fasilitas_teks.split(",") if item.strip()]

    id_baru = max([lapangan["id"] for lapangan in daftar_lapangan], default=0) + 1
    daftar_lapangan.append({
        "id": id_baru,
        "nama": nama,
        "jenis": jenis,
        "tarif": tarif,
        "fasilitas": fasilitas
    })
    print(f"✅ Lapangan {nama} berhasil ditambahkan dengan ID {id_baru}.")


def ubah_tarif():
    # Mengubah tarif lapangan berdasarkan ID yang dipilih admin.
    tampilkan_lapangan()
    id_lapangan = input_angka("Masukkan ID lapangan: ", 1)
    lapangan = cari_lapangan(id_lapangan)
    if lapangan is None:
        print("❌ Lapangan tidak ditemukan.")
    else:
        tarif_baru = input_angka("Masukkan tarif baru per jam: ", 1)
        lapangan["tarif"] = tarif_baru
        print(f'✅ Tarif {lapangan["nama"]} sekarang {format_rupiah(tarif_baru)}/jam.')


def menu_admin():
    # Memeriksa PIN sebelum admin dapat mengakses fitur pengelolaan.
    pin = input("Masukkan PIN Admin: ")
    if pin != PIN_ADMIN:
        print("❌ PIN salah. Akses admin ditolak.")
        return

    while True:
        print("\n" + "-" * 42)
        print("                MENU ADMIN")
        print("-" * 42)
        print("1. Lihat semua reservasi")
        print("2. Laporan pendapatan")
        print("3. Tambah lapangan baru")
        print("4. Ubah tarif lapangan")
        print("5. Kembali")
        print("-" * 42)

        pilihan = input_angka("Pilih menu (1-5): ", 1, 5)
        if pilihan == 1:
            if not daftar_reservasi:
                print("Belum ada reservasi.")
            else:
                for reservasi in daftar_reservasi:
                    print(f'{reservasi["kode"]} | {reservasi["nama"]} | '
                          f'{reservasi["nama_lapangan"]} | '
                          f'{reservasi["tanggal"].strftime("%d-%m-%Y")} | '
                          f'{reservasi["status"]} | '
                          f'{format_rupiah(reservasi["total_bayar"])}')
        elif pilihan == 2:
            laporan_pendapatan()
        elif pilihan == 3:
            tambah_lapangan()
        elif pilihan == 4:
            ubah_tarif()
        elif pilihan == 5:
            break


# ----------------------- PROGRAM UTAMA -----------------------

def main():
    # Fungsi utama untuk menampilkan banner dan menjalankan menu aplikasi.
    tampilkan_banner()
    while True:
        print("\n" + "=" * 42)
        print("             MENU UTAMA")
        print("=" * 42)
        print("1. Masuk sebagai PELANGGAN")
        print("2. Keluar")
        print("=" * 42)

        pilihan = input_angka("Pilih menu (1-2): ", 1, 2)
        if pilihan == 1:
            menu_pelanggan()
        elif pilihan == 2:
            print("Terima kasih. Semoga aktivitas olahragamu menyenangkan!")
            break


# Program dimulai dari fungsi main().
if __name__ == "__main__":
    main()
