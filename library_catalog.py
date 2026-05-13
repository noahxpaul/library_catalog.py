# A library catalog system with classes for books, ebooks, and catalog management. 


class Book:
    def __init__(self, title, author, year):
        if not title or not author:
            raise ValueError("Title and author cannot be empty.")
        if year <= 0:
            raise ValueError("Year must be a positive integer.")
        
        self.title = title
        self.author = author
        self.year = year
        self.checked_out = False

    def check_out(self):
        if self.checked_out:
            print(f"'{self.title}' is already checked out.")
        else:
            self.checked_out = True
            print(f"You have checked out '{self.title}'.")

    def return_book(self):
        if not self.checked_out:
            print(f"'{self.title}' was not checked out.")
        else:
            self.checked_out = False
            print(f"You have returned '{self.title}'.")

    def __repr__(self):
        status = "Checked Out" if self.checked_out else "Available"
        return f"'{self.title}' by {self.author} ({self.year}) - {status}"
    


class Ebook(Book):
    def __init__(self, title, author, year, file_size_mb):
        super().__init__(title, author, year)
        if file_size_mb <= 0:
            raise ValueError("File size must be a positive number.")
        self.file_size_mb = file_size_mb
        self.access_count = 0

    def check_out(self):
        self.access_count += 1
        print(f"You have accessed '{self.title}'. Access count: {self.access_count}")

    def return_book(self):
        print(f"Ebooks cannot be physically returned. '{self.title}' remains accessible.")

    def __repr__(self):
        base_repr = super().__repr__()
        return f"{base_repr} - File Size: {self.file_size_mb} MB"
    


class Catalog:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        if any(b.title == book.title for b in self.books):
            print(f"A book with the title '{book.title}' already exists in the catalog.")
        else:
            self.books.append(book)
            print(f"Added '{book.title}' to the catalog.")

    def search_by_title(self, keyword):
        return [b for b in self.books if keyword.lower() in b.title.lower()]

    def search_by_author(self, author):
        return [b for b in self.books if author.lower() in b.author.lower()]

    def get_available(self):
        available_books = [b for b in self.books if isinstance(b, Book) and not b.checked_out]
        available_ebooks = [b for b in self.books if isinstance(b, Ebook) and b.access_count < 5]
        return available_books + available_ebooks

    def summary(self):
        print("\nCatalog Summary:")
        for book in self.books:
            print(f"  {book}")


catalog = Catalog()
catalog.add_book(Book("Python Crash Course", "Eric Matthes", 2019))
catalog.add_book(Book("Clean Code", "Robert Martin", 2008))
catalog.add_book(Ebook("AI Engineering", "Chip Huyen", 2025, 15.2))

# Search
results = catalog.search_by_title("python")
print(results)  # Should find "Python Crash Course"

# Check out
catalog.books[0].check_out()
available = catalog.get_available()
print(f"Available: {len(available)} books")

catalog.summary()