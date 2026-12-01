def hitung_saldo_akhir(saldo_awal, lama_tahun, is_nasabah_aktif):
    saldo = float(saldo_awal)
    print(f"Saldo awal: Rp {saldo_awal}")
    print(f"Nasabah Aktif: {is_nasabah_aktif}")
    for tahun in range(1, lama_tahun + 1):
        if saldo >= 50000000:
            if is_nasabah_aktif:
                bunga_persen = 6.0
                admin = 10000
            else:
                bunga_persen = 4.0
                admin = 0
        elif saldo >= 10000000:
            if is_nasabah_aktif:
                bunga_persen = 4.0
                admin = 0
            else:
                bunga_persen = 2.5
                admin = 0
        else:
            bunga_persen = 0.0
            if is_nasabah_aktif:
                admin = 0
            else:
                admin = 5000
        saldo = saldo + (saldo * (bunga_persen / 100)) - admin
        print(f"Tahun ke-{tahun}:")
        print(f"Bunga: {bunga_persen}%")
        print(f"Biaya Admin: Rp {admin}")
        print(f"Saldo Akhir: Rp {saldo}")
    return saldo

saldo_awal = int(input("masukan saldo awal: "))
lama_tahun = int(input("masukan lama tahun: "))
aktif_input = input("apakah nasabah aktif? (y/n): ").lower()
is_nasabah_aktif = True if aktif_input == "y" else False
hitung_saldo_akhir(saldo_awal, lama_tahun, is_nasabah_aktif)