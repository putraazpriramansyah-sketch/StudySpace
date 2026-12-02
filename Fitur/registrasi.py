def registrasi():
    print("===============================")
    print("        REGISTRASI AKUN        ")
    print("===============================")

    username = input("Buat Username Baru: ")
    password = input("Buat Password Baru: ")

    file = open("Database Akun/akun.txt", "a")
    file.write(username + "|" + password + "\n")
    file.close()

    print("\nAkun Berhasil dibuat!")