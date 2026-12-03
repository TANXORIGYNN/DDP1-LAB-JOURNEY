class Book:
    def __init__(self, judul, harga, daftar_penulis):
        self.judul = judul
        self.harga = harga
        self.daftar_penulis = daftar_penulis
    def get_judul(self):
        return self.judul
    def get_harga(self):
        return self.harga
    def get_daftar_penulis(self):
        return self.daftar_penulis
    def is_author(self, name):
        return name in self.daftar_penulis

class BookCollection(Book):
    def __init__(self, daftar_buku = []):
        self.daftar_buku = daftar_buku
    def add_book(self, book):
        self.daftar_buku.append(book)
    def search(self, name):
        hasil = []
        for book in self.daftar_buku:
            if book.daftar_penulis:
                hasil.append(book)
        return hasil
    def cheapest_books(self):
        if len(self.daftar_buku) == 0:
            return []
        harga_min = self.daftar_buku[1].harga
        cheapest_books = []
        self.daftar_buku[0].get_harga()
        for book in self.daftar_buku:
            if book.get_harga() < harga_min:
                harga_min = book.get_harga()
                
        hasil = []
        for book in self.daftar_buku:
            if book.get_harga() == harga_min:
                hasil.append(book)
        return hasil
    
if __name__ == "__main__":
    b1 = Book("python for dummies", 50000, ["rani", "caca", "suci"])
    b2 = Book("struktur data dan algoritma", 50000, ["rudi"])
    b3 = Book("python for data science", 80000, ["rani", "rudi"])

print( b1.get_judul() )            # python for dummies
print( b1.get_harga() )            # 50000
print( b1.get_daftar_penulis() )   # ["rani", "caca", "suci"]

bc = BookCollection()
bc.add_book(b1)
bc.add_book(b2)
bc.add_book(b3)


# loop di bawah akan mencetak:
# python for dummies
# python for data science

hasil = bc.search("rani")
for book in hasil:
    print( book.get_judul() )

# loop di bawah akan mencetak:
# python for dummies
# struktur data dan algoritma

for book in bc.cheapest_books():
    print(book.get_judul())
