from md5_hash import MD5Hash
from sha1_hash import SHA1Hash
from sha256_hash import SHA256Hash
from sha512_hash import SHA512Hash
from hash_manager import HashManager


def main():

    print("================================")
    print(" PROGRAM HASHING STRING PYTHON ")
    print("================================")

    text = input("Masukkan text: ")

    print("\nPilih Algoritma:")
    print("1. MD5")
    print("2. SHA1")
    print("3. SHA256")
    print("4. SHA512")

    pilihan = input("Masukkan pilihan: ")

    algorithm = None

    if pilihan == "1":
        algorithm = MD5Hash()

    elif pilihan == "2":
        algorithm = SHA1Hash()

    elif pilihan == "3":
        algorithm = SHA256Hash()

    elif pilihan == "4":
        algorithm = SHA512Hash()

    else:
        print("Pilihan tidak valid")
        return


    manager = HashManager(algorithm)

    hasil = manager.generate_hash(text)

    print("\nHasil Hash:")
    print(hasil)


if __name__ == "__main__":
    main()