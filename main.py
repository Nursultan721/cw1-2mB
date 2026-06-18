class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def info(self):
        print(f"Название книги: {self.title}")
        print(f"Автор: {self.author}")


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)
        print(f"Добавлена книга {book}")

    def remove_book(self, title):
        for book in self.books:
            if book.title == title:
                self.books.remove(book)
                break
        print(f"Добавлена книга {title}")

    def show_books(self):
        if not self.books:
            print("Библиотека пуста")
        else:
            for book in self.books:
                book.info()
                print("-----")

    def __len__(self):
        return len(self.books)


book1 = Book("Атомные привычки", "Джеймс Клир")
book2 = Book("Что за гранью?", "Нэйтон Шипс")

library = Library()

library.add_book(book1)
library.add_book(book2)

library.show_books()

print("Всего книг:", len(library))

library.remove_book("Атомные привычки")

print("После удаления:", len(library))