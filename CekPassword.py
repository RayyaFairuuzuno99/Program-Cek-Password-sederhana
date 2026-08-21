
print("===== Program Cek Password =====")

hurufBesar = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
hurufKecil = "abcdefghijklmnopqrstuvwxyz"
hurufAngka = "1234567890"
hurufSimbol = "!@#$%^&*"

def Generator(karakter):
    if karakter in hurufBesar:
        return "BESAR"
    elif karakter in hurufKecil:
        return "KECIL"
    elif karakter in hurufAngka:
        return "ANGKA"
    elif karakter in hurufSimbol:
        return "SIMBOL"
    else:
        return "LAINNYA"
    
def main():
    hurufBesar = False
    hurufKecil = False
    hurufAngka = False
    hurufSimbol = False
    passwordAnda = ""
    
    input_teks = input("Masukan password yang ingin anda buat: ")
    passwordAnda = str(input_teks)
    
    while not hurufBesar and hurufKecil and hurufAngka and hurufSimbol:
        hurufBesar = False
        hurufKecil = False
        hurufAngka = False
        hurufSimbol = False
    
    if len(passwordAnda) < 8:
        print("Password anda terlalu pendek!")
    else:
        for karakter in passwordAnda:
            hasilCek = Generator(karakter)
            if hasilCek == "BESAR":
                hurufBesar = True
            elif hasilCek == "KECIL":
                hurufKecil = True
            elif hasilCek == "ANGKA":
                hurufAngka = True
            elif hasilCek == "SIMBOL":
                hurufSimbol = True
                
        if passwordAnda not in hurufBesar and hurufKecil and hurufAngka and hurufSimbol:
            print("Password anda belum sesuai ketentuan")
                
        print("Selamat, Berikut adalah Password anda: ", passwordAnda)
    
main()