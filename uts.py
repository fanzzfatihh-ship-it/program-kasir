# PROGRAM KASIR DAN PEMECAH KEMBALIAN CERDAS
# Toko Fatih Informatika

print("======================================")
print("       TOKO FATIH INFORMATIKA")
print("======================================")
print("Nama: Muhammad Fatihulhaq")
print("NIM: ISI_NIM_KAMU")
print("Kelas: PI 1A")
print("--------------------------------------")

# INPUT DATA PEMBELI
nama = input("Nama Pembeli: ")

# INPUT BARANG PERTAMA
harga1 = float(input("Harga Buku (Rp): "))
q1 = int(input("Jumlah Buku: "))

# INPUT BARANG KEDUA
harga2 = float(input("Harga Pulpen (Rp): "))
q2 = int(input("Jumlah Pulpen: "))

# INPUT STATUS MEMBER
member = input("Apakah Member? (ya/tidak): ").strip().lower()

# INPUT UANG BAYAR
bayar = int(input("Uang Bayar (Rp): "))

# PROSES PERHITUNGAN
subtotal = (harga1 * q1) + (harga2 * q2)

ppn = subtotal * 0.11

total = round(subtotal + ppn)

# PROSES BOOLEAN
dapat_voucher = (total >= 100000) and (member == "ya")

# HITUNG KEMBALIAN
kembalian = int(bayar - total)

# PEMECAHAN UANG KEMBALIAN
s500 = kembalian // 500000
kembalian = kembalian % 500000

s200 = kembalian // 200000
kembalian = kembalian % 200000

s100 = kembalian // 100000
kembalian = kembalian % 100000

s50 = kembalian // 50000
kembalian = kembalian % 50000

s20 = kembalian // 20000
kembalian = kembalian % 20000

s10 = kembalian // 10000
kembalian = kembalian % 10000

s5 = kembalian // 5000
kembalian = kembalian % 5000

s2 = kembalian // 2000
kembalian = kembalian % 2000

s1 = kembalian // 1000
kembalian = kembalian % 1000

# OUTPUT STRUK
print("\n======================================")
print("          STRUK PEMBAYARAN")
print("======================================")

print(f"Nama Pembeli : {nama}")
print(f"Nama Toko    : Toko Fatih Informatika")
print("--------------------------------------")

print(f"Buku         : Rp{harga1:,.0f} x {q1}")
print(f"Pulpen       : Rp{harga2:,.0f} x {q2}")

print("--------------------------------------")
print(f"Subtotal     : Rp{subtotal:,.0f}")
print(f"PPN 11%      : Rp{ppn:,.0f}")
print(f"Total Bayar  : Rp{total:,.0f}")
print(f"Uang Bayar   : Rp{bayar:,.0f}")
print(f"Voucher      : {dapat_voucher}")
print(f"Kembalian    : Rp{bayar-total:,.0f}")

print("--------------------------------------")
print("RINCIAN PECAHAN UANG")
print(f"Rp500.000 : {s500} lembar")
print(f"Rp200.000 : {s200} lembar")
print(f"Rp100.000 : {s100} lembar")
print(f"Rp50.000  : {s50} lembar")
print(f"Rp20.000  : {s20} lembar")
print(f"Rp10.000  : {s10} lembar")
print(f"Rp5.000   : {s5} lembar")
print(f"Rp2.000   : {s2} lembar")
print(f"Rp1.000   : {s1} lembar")

print("======================================")
print("       TERIMA KASIH TELAH BELANJA")
print("======================================")