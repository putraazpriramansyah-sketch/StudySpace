def tampilkan_jadwal(username):
    file = open("Database Pengguna/jadwal.txt", "r")
    print("\n===== DAFTAR JADWAL =====")
    ada = False

    for data in file:
        jadwal = data.strip().split("|")
        if len(jadwal) == 3 and jadwal[0] == username:
            print("Kegiatan   :", jadwal[1])
            print("Keterangan :", jadwal[2])
            print("------------------------")
            ada = True

    file.close()
    if not ada:
        print("Belum ada jadwal.")


def tambah_jadwal(username):
    kegiatan = input("Nama kegiatan: ")
    keterangan = input("Keterangan: ")
    file = open("Database Pengguna/jadwal.txt", "a")
    file.write(username + "|" + kegiatan + "|" + keterangan + "\n")
    file.close()
    print("Jadwal berhasil ditambahkan!")


def ubah_jadwal(username):
    tampilkan_jadwal(username)
    lama = input("Nama kegiatan yang ingin diubah: ")
    baru = input("Nama kegiatan baru: ")
    keterangan = input("Keterangan baru: ")

    file = open("Database Pengguna/jadwal.txt", "r")
    data_baru = []
    ada = False
    for data in file:
        jadwal = data.strip().split("|")
        if len(jadwal) == 3 and jadwal[0] == username and jadwal[1] == lama:
            jadwal[1] = baru
            jadwal[2] = keterangan
            ada = True
        data_baru.append("|".join(jadwal))
    file.close()

    file = open("Database Pengguna/jadwal.txt", "w")
    for data in data_baru:
        file.write(data + "\n")
    file.close()
    print("Jadwal berhasil diubah!" if ada else "Jadwal tidak ditemukan!")


def hapus_jadwal(username):
    tampilkan_jadwal(username)
    nama = input("Nama kegiatan yang ingin dihapus: ")

    file = open("Database Pengguna/jadwal.txt", "r")
    data_baru = []
    ada = False
    for data in file:
        jadwal = data.strip().split("|")
        if len(jadwal) == 3 and jadwal[0] == username and jadwal[1] == nama:
            ada = True
        else:
            data_baru.append(data.strip())
    file.close()

    file = open("Database Pengguna/jadwal.txt", "w")
    for data in data_baru:
        file.write(data + "\n")
    file.close()
    print("Jadwal berhasil dihapus!" if ada else "Jadwal tidak ditemukan!")
