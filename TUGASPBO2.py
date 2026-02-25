class Book:
    total_books = 0
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.is_borrowed = False
        Book.total_books += 1

    def borrow(self):
        if not self.is_borrowed:
            self.is_borrowed = True
            return True
        return False

    def return_book(self):
        if self.is_borrowed:
            self.is_borrowed = False
            return True
        return False

class Member:
    total_members = 0
    def __init__(self, name, member_id):
        self.name = name
        self.member_id = member_id
        Member.total_members += 1

class Staff:
    total_staff = 0
    def __init__(self, name, staff_id):
        self.name = name
        self.staff_id = staff_id
        Staff.total_staff += 1

class BorrowTransaction:
    total_transactions = 0
    def __init__(self, book, member, staff, borrow_date):
        self.book = book
        self.member = member
        self.staff = staff
        self.borrow_date = borrow_date
        self.return_date = None
        BorrowTransaction.total_transactions += 1

    def process_borrow(self):
        if self.book.borrow():
            return f"Buku '{self.book.title}' berhasil dipinjam oleh {self.member.name}."
        return "Gagal: Buku sudah dipinjam."

    def process_return(self, return_date):
        if self.book.return_book():
            self.return_date = return_date
            return f"Buku '{self.book.title}' telah dikembalikan pada {return_date}."
        return "Gagal: Buku tidak dalam status dipinjam."

    def tampilkan_info(self):
        print("\n=== Detail Peminjaman ===")
        print(f"Anggota: {self.member.name}")
        print(f"Buku: {self.book.title}")
        print(f"Tanggal Pinjam: {self.borrow_date}")
        print(f"Tanggal Kembali: {self.return_date}")
        print(f"Diproses oleh: {self.staff.name}")
        print("-" * 25)

# --- TEST PROGRAM (Bagian ini yang membuat output rapi) ---

# 1. Inisialisasi Data
buku1 = Book("Mendaki", "Icha Arsyika", "111")
mhs1 = Member("Arsy Azzahra", "M01")
staff1 = Staff("Admin", "S01")

# 2. Eksekusi Transaksi
transaksi1 = BorrowTransaction(buku1, mhs1, staff1, "16-08-2026")

# TAMPILKAN 1: Saat baru dipinjam
print(transaksi1.process_borrow())
transaksi1.tampilkan_info()

# TAMPILKAN 2: Setelah dikembalikan
print(transaksi1.process_return("01-12-2026"))
transaksi1.tampilkan_info()

# TAMPILKAN 3: Total Data (Opsional)
print(f"\nTotal Buku: {Book.total_books}")
print(f"Total Transaksi: {BorrowTransaction.total_transactions}")