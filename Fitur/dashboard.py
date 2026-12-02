def baca_data(nama_file, username):
    file = open(nama_file, "r")
    daftar = []

    for data in file:
        bagian = data.strip().split("|")
        if bagian[0] == username:
            daftar.append(bagian[1])

    file.close()
    return daftar


def tampilkan_dashboard(username):
    tugas = baca_data("Database Pengguna/tugas.txt", username)
    jadwal = baca_data("Database Pengguna/jadwal.txt", username)
    target = baca_data("Database Pengguna/target.txt", username)

    print("\n====================================")
    print("              DASHBOARD")
    print("====================================")
    print("Selamat datang,", username)

    print("\nRINGKASAN TUGAS")
    print("Total Tugas :", len(tugas))
    if tugas:
        nomor = 1
        for nama in tugas:
            print(str(nomor) + ".", nama)
            nomor += 1
    else:
        print("Belum ada tugas.")

    print("\nRINGKASAN JADWAL")
    print("Total Jadwal :", len(jadwal))
    if jadwal:
        nomor = 1
        for nama in jadwal:
            print(str(nomor) + ".", nama)
            nomor += 1
    else:
        print("Belum ada jadwal.")

    print("\nRINGKASAN TARGET BELAJAR")
    print("Total Target :", len(target))
    if target:
        nomor = 1
        for nama in target:
            print(str(nomor) + ".", nama)
            nomor += 1
    else:
        print("Belum ada target belajar.")

    print("====================================")
