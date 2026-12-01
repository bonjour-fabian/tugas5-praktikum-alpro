def format_rupiah(nominal):
    return f"Rp{nominal:,.0f}".replace(",", ".")

def tampilkan_menu():
    print("====== OUR MENU ======")
    print("1. Korean Fried Chicken   Rp25.000")
    print("2. Tteokbokki             Rp20.000")
    print("3. Ramyeon                Rp18.000")
    print("4. Beef Rice Bowl         Rp28.000")
    print("5. Korean Garlic Bread    Rp15.000")
    print("6. Iced Chocolate         Rp12.000")
    print("7. Matcha Latte           Rp15.000")
    print("======================")

def hitung_subtotal(harga, jumlah):
    return harga * jumlah

def hitung_ongkir(jarak):
    if 0 <= jarak <= 3:
        return 5000
    elif jarak <= 6:
        return 8000
    elif jarak <= 10:
        return 12000
    else:
        return 15000

def hitung_diskon(subtotal):
    if subtotal < 50000:
        persen = 0
    elif subtotal <= 99999:
        persen = 5
    else:
        persen = 10
    nominal = int(subtotal * (persen / 100))
    return persen, nominal

def cetak_receipt(nama, alamat, daftar_pesanan, total_belanja, persen_diskon, nominal_diskon, jarak, ongkir, total_bayar):
    print("\n============= RECEIPT ============")
    print("======= SUNFLOWER'S MAISON =======")
    print(f"Nama   : {nama}")
    print(f"Alamat : {alamat}\n")
    for item in daftar_pesanan:
        print(item[0])
        print(f"Jumlah   : {item[1]}")
        print(f"Harga    : {format_rupiah(item[2])}")
        print(f"Subtotal : {format_rupiah(item[3])}\n")
    print(f"Total Belanja : {format_rupiah(total_belanja)}")
    print(f"Diskon        : {persen_diskon}%")
    print(f"Nominal Diskon: {format_rupiah(nominal_diskon)}")
    print(f"Jarak         : {jarak} km")
    print(f"Ongkos Kirim  : {format_rupiah(ongkir)}")
    print(f"TOTAL BAYAR   : {format_rupiah(total_bayar)}")
    print("==================================")
    print("THANK YOU FOR ORDERING!")
    print("SUNFLOWER'S MAISON")
    print("==================================")

print("======== SUNFLOWER'S MAISON ========")
nama = input("Masukkan nama pelanggan: ")
alamat = input("Masukkan alamat pengiriman: ")
tampilkan_menu()

daftar_pesanan = []
total_belanja = 0

while True:
    kode = int(input("Pilih kode menu (1-7): "))
    if kode < 1 or kode > 7:
        print("Kode menu tidak valid!")
        continue
    jumlah = int(input("Masukkan jumlah pesanan: "))
    if jumlah <= 0:
        print("Jumlah pesanan tidak valid!")
        continue

    if kode == 1:
        nama_menu = "Korean Fried Chicken"
        harga = 25000
    elif kode == 2:
        nama_menu = "Tteokbokki"
        harga = 20000
    elif kode == 3:
        nama_menu = "Ramyeon"
        harga = 18000
    elif kode == 4:
        nama_menu = "Beef Rice Bowl"
        harga = 28000
    elif kode == 5:
        nama_menu = "Korean Garlic Bread"
        harga = 15000
    elif kode == 6:
        nama_menu = "Iced Chocolate"
        harga = 12000
    else:
        nama_menu = "Matcha Latte"
        harga = 15000

    subtotal = hitung_subtotal(harga, jumlah)
    total_belanja += subtotal
    daftar_pesanan.append([nama_menu, jumlah, harga, subtotal])
    print(f"{nama_menu} berhasil ditambahkan!")

    while True:
        lanjut = input("Ingin menambah pesanan? (y/n): ").lower()
        if lanjut == "y" or lanjut == "n":
            break
        print("Input tidak valid! Masukkan y atau n.")
    if lanjut == "n":
        break

while True:
    jarak = float(input("Masukkan jarak pengiriman (km): "))
    if jarak >= 0:
        break
    print("Jarak tidak valid!")

persen_diskon, nominal_diskon = hitung_diskon(total_belanja)
ongkir = hitung_ongkir(jarak)
total_bayar = total_belanja - nominal_diskon + ongkir

jarak_tampil = int(jarak) if jarak == int(jarak) else jarak
cetak_receipt(nama, alamat, daftar_pesanan, total_belanja, persen_diskon, nominal_diskon, jarak_tampil, ongkir, total_bayar)