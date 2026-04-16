class Book:
    def __init__(self, book_id, title, author, year):
        # 1
        self.book_id = book_id
        # 2
        self.title = title
        # 3
        self.author = author
        # 4
        self.year = year
        # 5
        self.is_borrowed = False

    def __str__(self):
        # 6
        status = "Borrowed" if self.is_borrowed else "Available"
        # 7
        return f"[{self.book_id}] {self.title} - {self.author} ({self.year}) | {status}"


class Library:
    def __init__(self):
        # 8
        self.books = {}

    def add_book(self, book):
        # 9
        if book.book_id in self.books:
            print("❌ ID mavjud")
            return
        # 10
        self.books[book.book_id] = book
        print("✅ Qo‘shildi")

    def borrow_book(self, book_id):
        # 11
        if book_id not in self.books:
            print("❌ Topilmadi")
            return

        book = self.books[book_id]
        # 12
        if book.is_borrowed:
            print("❌ Olingan")
        else:
            # 13
            book.is_borrowed = True
            print("📚 Berildi")

    def return_book(self, book_id):
        # 14
        if book_id not in self.books:
            print("❌ Topilmadi")
            return

        book = self.books[book_id]
        # 15
        if not book.is_borrowed:
            print("⚠️ Allaqachon mavjud")
        else:
            # 16
            book.is_borrowed = False
            print("🔄 Qaytdi")

    def show_books(self):
        # 17
        if not self.books:
            print("📭 Bo‘sh")
            return

        # 18
        for book in self.books.values():
            print(book)

    def search(self, keyword):
        # 19
        found = False
        for book in self.books.values():
            # 20
            if keyword.lower() in book.title.lower() or keyword.lower() in book.author.lower():
                print(book)
                found = True

        # 21
        if not found:
            print("🔍 Yo‘q")

    def stats(self):
        # 22
        total = len(self.books)
        # 23
        borrowed = sum(1 for b in self.books.values() if b.is_borrowed)
        # 24
        available = total - borrowed

        # 25
        print(total, available, borrowed)


def menu():
    # 26
    lib = Library()

    while True:
        print("\n1.Add\n2.Borrow\n3.Return\n4.Show\n5.Search\n6.Stats\n0.Exit")
        choice = input(">> ")

        if choice == "1":
            # 27
            book_id = input()
            title = input()
            author = input()
            year = input()
            lib.add_book(Book(book_id, title, author, year))

        elif choice == "2":
            # 28
            lib.borrow_book(input("ID: "))

        elif choice == "3":
            # 29
            lib.return_book(input("ID: "))

        elif choice == "4":
            # 30
            lib.show_books()

        elif choice == "5":
            # 31
            lib.search(input("Key: "))

        elif choice == "6":
            # 32
            lib.stats()

        elif choice == "0":
            # 33
            break


if __name__ == "__main__":
    # 34
    menu()
