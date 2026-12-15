playlist = {}

while True:
    print("\n1.Buat playlist 2.Tambah lagu 3.Lihat semua 4.Cari lagu 5.Hapus lagu 6.Hapus playlist 7.Keluar")
    menu = input("Pilih: ")

    if menu == "1":
        nama = input("Nama playlist: ")
        playlist[nama] = {}

    elif menu == "2":
        nama = input("Nama playlist: ")
        judul = input("Judul lagu: ")
        penyanyi = input("Penyanyi: ")
        try:
            playlist[nama][judul] = penyanyi
        except KeyError:
            print("Playlist tidak ada")

    elif menu == "3":
        print(playlist)

    elif menu == "4":
        judul = input("Judul lagu: ")
        for nama in playlist:
            if judul in playlist[nama]:
                print("Ada di playlist", nama)

    elif menu == "5":
        nama = input("Nama playlist: ")
        judul = input("Judul lagu: ")
        try:
            del playlist[nama][judul]
        except KeyError:
            print("Playlist atau lagu tidak ada")

    elif menu == "6":
        nama = input("Nama playlist: ")
        try:
            del playlist[nama]
        except KeyError:
            print("Playlist tidak ada")

    elif menu == "7":
        break
