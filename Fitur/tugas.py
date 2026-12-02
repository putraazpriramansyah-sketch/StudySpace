def tampilkan_tugas(username):
    file = open("Database Pengguna/tugas.txt", "r")
    print("\n===== DAFTAR TUGAS =====")
    ada = False

    for data in file:
        tugas = data.strip().split("|")
        if len(tugas) == 2 and tugas[0] == username:
            print("-", tugas[1])
            ada = True

    file.close()
    if not ada:
        print("Belum ada tugas.")


def tambah_tugas(username):
    nama = input("Masukkan nama tugas: ")
    file = open("Database Pengguna/tugas.txt", "a")
    file.write(username + "|" + nama + "\n")
    file.close()
    print("Tugas berhasil ditambahkan!")


def ubah_tugas(username):
    tampilkan_tugas(username)
    lama = input("Nama tugas yang ingin diubah: ")
    baru = input("Nama tugas baru: ")

    file = open("Database Pengguna/tugas.txt", "r")
    data_baru = []
    ada = False
    for data in file:
        tugas = data.strip().split("|")
        if len(tugas) == 2 and tugas[0] == username and tugas[1] == lama:
            tugas[1] = baru
            ada = True
        data_baru.append("|".join(tugas))
    file.close()

    file = open("Database Pengguna/tugas.txt", "w")
    for data in data_baru:
        file.write(data + "\n")
    file.close()
    print("Tugas berhasil diubah!" if ada else "Tugas tidak ditemukan!")


def hapus_tugas(username):
    tampilkan_tugas(username)
    nama = input("Nama tugas yang ingin dihapus: ")

    file = open("Database Pengguna/tugas.txt", "r")
    data_baru = []
    ada = False
    for data in file:
        tugas = data.strip().split("|")
        if len(tugas) == 2 and tugas[0] == username and tugas[1] == nama:
            ada = True
        else:
            data_baru.append(data.strip())
    file.close()

    file = open("Database Pengguna/tugas.txt", "w")
    for data in data_baru:
        file.write(data + "\n")
    file.close()
    print("Tugas berhasil dihapus!" if ada else "Tugas tidak ditemukan!")
