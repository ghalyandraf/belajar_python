import os


def clear():
    os.system("cls" if os.name == "nt" else "clear")


def main():
    menu = [
        ("Nasi Goreng", 18000),
        ("Chicken Teriyaki", 25000),
        ("French Fries", 12000),
        ("Iced Coffee", 15000),
    ]

    pesanan = []

    while True:
        print("\n=== MENU MAKANAN ===")
        for nomor, (nama, harga) in enumerate(menu, start=1):
            print(f"{nomor}. {nama} - Rp {harga:,}".replace(",", "."))

        print("5. Lihat pesanan")
        print("6. Selesai")

        pilihan = input("Pilih nomor menu: ")

        if pilihan in ("1", "2", "3", "4"):
            index = int(pilihan) - 1
            nama, harga = menu[index]

            jumlah = int(input("Jumlah pesanan: "))
            pesanan.append((nama, harga, jumlah))
            print(f"{nama} x{jumlah} berhasil ditambahkan.")

        elif pilihan == "5":
            if not pesanan:
                print("Belum ada pesanan.")
                continue

            total = 0
            print("\n=== PESANAN ANDA ===")
            for nama, harga, jumlah in pesanan:
                subtotal = harga * jumlah
                total += subtotal
                print(f"{nama} x{jumlah} = Rp {subtotal:,}".replace(",", "."))
            print(f"Total bayar: Rp {total:,}".replace(",", "."))

        elif pilihan == "6":
            print("Terima kasih, pesanan selesai!")
            break

        else:
            print("Pilihan tidak tersedia.")


if __name__ == "__main__":
    main()