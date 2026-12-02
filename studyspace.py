from Fitur import login, registrasi, tugas, jadwal, target, dashboard


def menu_awal():
    print("\n========== STUDYSPACE ==========")
    print("\n  Selamat datang di Studyspace  ")
    print("\n================================")
    print("1. Login")
    print("2. Registrasi")
    print("3. Keluar")


def menu_utama():
    print("\n========== MENU UTAMA ==========")
    print("1. Dashboard")
    print("2. Manajemen Tugas")
    print("3. Jadwal Kegiatan")
    print("4. Target Belajar")
    print("5. Logout")
    print("6. Keluar Program")


def menu_tugas(username):
    while True:
        print("\n========== MANAJEMEN TUGAS ==========")
        print("1. Tampilkan Tugas")
        print("2. Tambah Tugas")
        print("3. Ubah Tugas")
        print("4. Hapus Tugas")
        print("5. Kembali")
        print("====================================")
        pilihan = input("Pilih: ")

        if pilihan == "1":
            tugas.tampilkan_tugas(username)
        elif pilihan == "2":
            tugas.tambah_tugas(username)
        elif pilihan == "3":
            tugas.ubah_tugas(username)
        elif pilihan == "4":
            tugas.hapus_tugas(username)
        elif pilihan == "5":
            break
        else:
            print("Pilihan tidak tersedia!")


def menu_jadwal(username):
    while True:
        print("\n========== JADWAL KEGIATAN ==========")
        print("1. Tampilkan Jadwal")
        print("2. Tambah Jadwal")
        print("3. Ubah Jadwal")
        print("4. Hapus Jadwal")
        print("5. Kembali")
        print("====================================")
        pilihan = input("Pilih: ")

        if pilihan == "1":
            jadwal.tampilkan_jadwal(username)
        elif pilihan == "2":
            jadwal.tambah_jadwal(username)
        elif pilihan == "3":
            jadwal.ubah_jadwal(username)
        elif pilihan == "4":
            jadwal.hapus_jadwal(username)
        elif pilihan == "5":
            break
        else:
            print("Pilihan tidak tersedia!")


def menu_target(username):
    while True:
        print("\n========== TARGET BELAJAR ==========")
        print("1. Tampilkan Target")
        print("2. Tambah Target")
        print("3. Ubah Target")
        print("4. Hapus Target")
        print("5. Kembali")
        print("====================================")
        pilihan = input("Pilih: ")

        if pilihan == "1":
            target.tampilkan_target(username)
        elif pilihan == "2":
            target.tambah_target(username)
        elif pilihan == "3":
            target.ubah_target(username)
        elif pilihan == "4":
            target.hapus_target(username)
        elif pilihan == "5":
            break
        else:
            print("Pilihan tidak tersedia!")


keluar_program = False

while not keluar_program:
    menu_awal()
    pilihan = input("Pilih: ")

    if pilihan == "1":
        username = login.login()
        if username is None:
            continue

        print("Berhasil masuk ke StudySpace!")
        while True:
            menu_utama()
            pilihan = input("Pilih: ")

            if pilihan == "1":
                dashboard.tampilkan_dashboard(username)
            elif pilihan == "2":
                menu_tugas(username)
            elif pilihan == "3":
                menu_jadwal(username)
            elif pilihan == "4":
                menu_target(username)
            elif pilihan == "5":
                print("Anda telah logout.")
                break
            elif pilihan == "6":
                print("Terima kasih telah menggunakan StudySpace!")
                keluar_program = True
                break
            else:
                print("Pilihan tidak tersedia!")

    elif pilihan == "2":
        registrasi.registrasi()
    elif pilihan == "3":
        keluar_program = True
        print("Terima kasih telah menggunakan StudySpace!")
    else:
        print("Pilihan tidak tersedia!")
