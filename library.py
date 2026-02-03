from book import Book
from member import Member

class Library:
    def __init__(self):
        self.books={}
        self.members={}
        
    def add_book(self,book_id,title,author,copies=1):
        if book_id in self.books:
            self.books[book_id].copies += copies
        else:
            self.books[book_id] = Book(book_id,title,author,copies)
            
    def display_books(self):
        if not self.books:
            print("No books available.")
            return
        for book in self.books.values():
            print(book)
            
    def register_member(self,member_id,name):
        if member_id in self.members:
            print("Member already exists!")
        else:
            self.members[member_id] = Member(member_id,name)
    
    def borrow_book(self,member_id,book_id):
        if member_id not in self.members:
            print("member not found!")
            return
        if book_id not in self.books:
            print("Book not found")
            return
        if self.books[book_id].copies<=0:
            print("Book is not available")
            return
        self.books[book_id].copies -=1
        self.members[member_id].borrowed_books.append(book_id)
        print("Book borrowed successfully")
        
    def return_book(self,member_id,book_id):
        if member_id not in self.members:
            print("Member not found!")
            return
        if book_id not in self.members [member_id].borrowed_books:
            print("This member didn't borrowed this book!")
            return
        self.members[member_id].borrowed_books.remove(book_id)
        self.books[book_id].copies +=1
        print("Book returned successfully!")
        