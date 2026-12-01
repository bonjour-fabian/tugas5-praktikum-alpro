def hitung_jam_selesai(jam_mulai, durasi):
    return jam_mulai + durasi

def cek_ketersediaan(lab, jam_mulai, durasi, jadwal_terima):
    if durasi <= 0:
        return False, "Durasi harus lebih dari 0 jam"
    jam_selesai = hitung_jam_selesai(jam_mulai, durasi)
    if jam_mulai < 8 or jam_selesai > 17:
        return False, "Di luar jam operasional (08.00-17.00)"
    for item in jadwal_terima:
        if item[0] == lab:
            if jam_mulai < item[2] and jam_selesai > item[1]:
                return False, "Jadwal bertabrakan"
    return True, ""

def hitung_efisiensi(total_durasi):
    return (total_durasi / 9) * 100

jumlah = int(input("Masukkan jumlah pemesanan: "))
daftar_semua = []
jadwal_terima = []

durasi_komputer = 0
durasi_kimia = 0
durasi_fisika = 0

for i in range(1, jumlah + 1):
    print(f"Pemesanan ke-{i}")
    nama = input("Nama pemesan : ")
    lab = input("Laboratorium : ")
    jam_mulai = int(input("Jam mulai    : "))
    durasi = int(input("Durasi       : "))
    jam_selesai = hitung_jam_selesai(jam_mulai, durasi)
    
    if lab != "Lab Komputer" and lab != "Lab Kimia" and lab != "Lab Fisika":
        status = "DITOLAK"
        alasan = "Laboratorium tidak tersedia"
    else:
        tersedia, alasan = cek_ketersediaan(lab, jam_mulai, durasi, jadwal_terima)
        if tersedia:
            status = "DITERIMA"
            jadwal_terima.append([lab, jam_mulai, jam_selesai])
            if lab == "Lab Komputer":
                durasi_komputer += durasi
            elif lab == "Lab Kimia":
                durasi_kimia += durasi
            elif lab == "Lab Fisika":
                durasi_fisika += durasi
        else:
            status = "DITOLAK"
    daftar_semua.append([nama, lab, jam_mulai, jam_selesai, status, alasan])

print("\nREKAPITULASI PENJADWALAN LABORATORIUM")
print("======================================")
for i in range(len(daftar_semua)):
    data = daftar_semua[i]
    print(f"{i + 1}. {data[0]}")
    print(f"Laboratorium : {data[1]}")
    print(f"Waktu        : {data[2]:02d}.00-{data[3]:02d}.00")
    print(f"Status       : {data[4]}")
    if data[4] == "DITOLAK":
        print(f"Alasan       : {data[5]}")

ef_komputer = hitung_efisiensi(durasi_komputer)
ef_kimia = hitung_efisiensi(durasi_kimia)
ef_fisika = hitung_efisiensi(durasi_fisika)
rata_efisiensi = (ef_komputer + ef_kimia + ef_fisika) / 3

terpadat_nama = "Lab Komputer"
terpadat_durasi = durasi_komputer
if durasi_kimia > terpadat_durasi:
    terpadat_nama = "Lab Kimia"
    terpadat_durasi = durasi_kimia
if durasi_fisika > terpadat_durasi:
    terpadat_nama = "Lab Fisika"
    terpadat_durasi = durasi_fisika

print("\nANALISIS PENGGUNAAN")
print("===================")
print("Laboratorium\tTotal Durasi\tEfisiensi")
print(f"Lab Komputer\t{durasi_komputer} jam\t\t{ef_komputer:.2f}%")
print(f"Lab Kimia\t{durasi_kimia} jam\t\t{ef_kimia:.2f}%")
print(f"Lab Fisika\t{durasi_fisika} jam\t\t{ef_fisika:.2f}%")
print(f"Rata-rata Efisiensi: {rata_efisiensi:.2f}%")
print(f"Laboratorium Terpadat: {terpadat_nama}")
print(f"Total Durasi         : {terpadat_durasi} jam")