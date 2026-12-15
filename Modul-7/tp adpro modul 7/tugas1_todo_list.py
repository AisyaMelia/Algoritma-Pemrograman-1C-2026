tugas = {}

while True:
    print("\n1.Tambah 2.Lihat 3.Selesai 4.Hapus 5.Hitung 6.Keluar")
    menu = input("Pilih: ")

    if menu == "1":
        nama = input("Nama tugas: ")
        tugas[nama] = "belum"

    elif menu == "2":
        print(tugas)

    elif menu == "3":
        nama = input("Nama tugas: ")
        try:
            tugas[nama] = tugas[nama]
            tugas[nama] = "selesai"
        except KeyError:
            print("Tugas tidak ada")

    elif menu == "4":
        nama = input("Nama tugas: ")
        try:
            del tugas[nama]
        except KeyError:
            print("Tugas tidak ada")

    elif menu == "5":
        selesai = 0
        belum = 0
        for status in tugas.values():
            if status == "selesai":
                selesai = selesai + 1
            else:
                belum = belum + 1
        print("Selesai:", selesai)
        print("Belum:", belum)

    elif menu == "6":
        break
