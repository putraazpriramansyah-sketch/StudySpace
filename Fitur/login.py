def login():
    print("===============================")
    print("          LOGIN AKUN")
    print("===============================")

    username = input("Username : ")
    password = input("Password : ")

    file = open("Database Akun/akun.txt", "r")
    status = False

    for data in file:
        data = data.strip()
        akun = data.split("|")

        if akun[0] == username and akun[1] == password:
            status = True
            break

    file.close()

    if status:
        print("\n Login Anda Berhasil! Selamat Datang,", username)
        return username
    else:
        print("\n Username dan Password yang dimasukkan Salah")
        return None

