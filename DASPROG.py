import os


def clear():
    os.system("cls" if os.name == "nt" else "clear")


def format_rupiah(angka):
    return f"Rp {angka:,}".replace(",", ".")


def tampilkan_pesanan(pesanan):
    print("\n" + "=" * 45)
    print("               PESANAN ANDA")
    print("=" * 45)

    total = 0
    for nomor, (nama, harga, jumlah) in enumerate(pesanan, start=1):
        subtotal = harga * jumlah
        total += subtotal
        print(f"{nomor}. {nama}")
        print(f"   {jumlah} x {format_rupiah(harga)} = {format_rupiah(subtotal)}")

    print("-" * 45)
    print("TOTAL HARGA".ljust(27) + format_rupiah(total).rjust(17))
    print("=" * 45)
    return total


def main():
    menu = [
        ("Nasi Goreng", 18000),
        ("Chicken Teriyaki", 25000),
        ("French Fries", 12000),
        ("Iced Coffee", 15000),
    ]

    pesanan = []

    while True:
        print("\n" + "=" * 35)
        print("           MENU MAKANAN")
        print("=" * 35)

        for nomor, (nama, harga) in enumerate(menu, start=1):
            print(f"{nomor}. {nama:<18} {format_rupiah(harga):>10}")

        print("-" * 35)
        print("5. Lihat pesanan")
        print("6. Selesai")
        print("=" * 35)

        pilihan = input("Pilih nomor menu: ")

        if pilihan in ("1", "2", "3", "4"):
            index = int(pilihan) - 1
            nama, harga = menu[index]

            try:
                jumlah = int(input("Masukkan jumlah pesanan: "))
                if jumlah <= 0:
                    print("Jumlah pesanan harus lebih dari 0.")
                    continue
            except ValueError:
                print("Jumlah pesanan harus berupa angka.")
                continue

            pesanan.append((nama, harga, jumlah))
            subtotal = harga * jumlah

            print("\n" + "-" * 45)
            print("Menu berhasil ditambahkan!")
            print(f"Menu terpilih : {nama}")
            print(f"Harga satuan  : {format_rupiah(harga)}")
            print(f"Jumlah        : {jumlah}")
            print(f"Subtotal      : {format_rupiah(subtotal)}")
            print("-" * 45)

        elif pilihan == "5":
            if not pesanan:
                print("\nBelum ada pesanan.")
            else:
                tampilkan_pesanan(pesanan)

        elif pilihan == "6":
            if not pesanan:
                print("\nBelum ada pesanan.")
                continue

            total = tampilkan_pesanan(pesanan)

            while True:
                try:
                    uang_bayar = int(input("Masukkan uang bayar: ").replace(".", ""))
                    break
                except ValueError:
                    print("Uang bayar harus berupa angka.")

            if uang_bayar < total:
                kekurangan = total - uang_bayar
                print("\n" + "!" * 45)
                print("UANG PEMBAYARAN BELUM CUKUP")
                print(f"Kekurangan     : {format_rupiah(kekurangan)}")
                print("!" * 45)
            else:
                kembalian = uang_bayar - total
                print("\n" + "=" * 45)
                print("               STRUK PEMBAYARAN")
                print("=" * 45)
                print("Total belanja".ljust(27) + format_rupiah(total).rjust(17))
                print("Uang bayar".ljust(27) + format_rupiah(uang_bayar).rjust(17))
                print("Kembalian".ljust(27) + format_rupiah(kembalian).rjust(17))
                print("=" * 45)
                print("      Terima kasih, pesanan selesai!")
                print("=" * 45)
                break

        else:
            print("\nPilihan tidak tersedia.")


if __name__ == "__main__":
    main()