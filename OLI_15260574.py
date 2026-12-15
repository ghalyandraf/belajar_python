print("list harga oli")
print("1. Penzoil = 50000")
print("2. Top One = 40000" )
print("3. Shel Helix = 30000")
print("4. Mesran = 25000")

print("================================")
#input
print("DATA PENJUALAN OLI")
print("================================")
print("Masukkan Nama Pembeli : ")
nama = input()
print("===============================")
print("Masukan Jumlah barang")
jumlah = int(input())
print("================================")
print("Data Penjualan Oli")
print("Nama Pembeli : " + str(nama))
print("Jumlah Barang : " + str(jumlah))
print("================================")
print("Masukan Kode Oli : ")
kode = int(input())
print("================================")

print("Kode Oli : " + str(kode))
print("Beli Barang : ")

input()
if kode == 1:
    print("Oli = " + "Penzoil")
    print("harga =" + "50000")
elif kode == 2:
    print("Oli = " + "Top One")
    print("harga =" + "40000")
elif kode == 3:
    print("Oli = " + "Shel Helix")
    print("harga =" + "30000")
elif kode == 4:
    print("Oli = " + "Mesran")
    print("harga =" + "25000")
else:
    print("Kode Oli Tidak Tersedia")

print("================================")
print("TOTAL PEMBAYARAN")
if kode == 1:
    print("Total Harga =", 50000 * jumlah)
elif kode == 2:
    print("Total Harga =", 40000 * jumlah)
elif kode == 3:
    print("Total Harga =", 30000 * jumlah)
elif kode == 4:
    print("Total Harga =", 25000 * jumlah)

print("Uang yang dibayarkan : ")
uang_dibayarkan = int(input())
print("Kembalian : ", uang_dibayarkan - (jumlah * harga))
print("Uang Kembali : ", uang_dibayarkan - (jumlah * harga))
if uang_dibayarkan < (jumlah * harga):
    print("Uang Kurang : ", (jumlah * harga) - uang_dibayarkan)

print("===============TERIMAKASIH=================")