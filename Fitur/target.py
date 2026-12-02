def tampilkan_target(username):
    file = open("Database Pengguna/target.txt", "r")
    print("\n===== DAFTAR TARGET BELAJAR =====")
    ada = False

    for data in file:
        target = data.strip().split("|")
        if len(target) == 3 and target[0] == username:
            print("Target     :", target[1])
            print("Keterangan :", target[2])
            print("-------------------------------")
            ada = True

    file.close()
    if not ada:
        print("Belum ada target belajar.")


def tambah_target(username):
    nama = input("Nama target: ")
    keterangan = input("Keterangan: ")
    file = open("Database Pengguna/target.txt", "a")
    file.write(username + "|" + nama + "|" + keterangan + "\n")
    file.close()
    print("Target berhasil ditambahkan!")


def ubah_target(username):
    tampilkan_target(username)
    lama = input("Nama target yang ingin diubah: ")
    baru = input("Nama target baru: ")
    keterangan = input("Keterangan baru: ")

    file = open("Database Pengguna/target.txt", "r")
    data_baru = []
    ada = False
    for data in file:
        target = data.strip().split("|")
        if len(target) == 3 and target[0] == username and target[1] == lama:
            target[1] = baru
            target[2] = keterangan
            ada = True
        data_baru.append("|".join(target))
    file.close()

    file = open("Database Pengguna/target.txt", "w")
    for data in data_baru:
        file.write(data + "\n")
    file.close()
    print("Target berhasil diubah!" if ada else "Target tidak ditemukan!")


def hapus_target(username):
    tampilkan_target(username)
    nama = input("Nama target yang ingin dihapus: ")

    file = open("Database Pengguna/target.txt", "r")
    data_baru = []
    ada = False
    for data in file:
        target = data.strip().split("|")
        if len(target) == 3 and target[0] == username and target[1] == nama:
            ada = True
        else:
            data_baru.append(data.strip())
    file.close()

    file = open("Database Pengguna/target.txt", "w")
    for data in data_baru:
        file.write(data + "\n")
    file.close()
    print("Target berhasil dihapus!" if ada else "Target tidak ditemukan!")
