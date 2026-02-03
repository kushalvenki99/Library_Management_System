class Book:
    def __init__ (self,book_id,title,author,copies=1):
        self.book_id=book_id
        self.title=title
        self.author=author
        self.copies=copies
    def __str__(self):
        return f"{self.book_id} |{self.title} |{self.author} |copies: {self.copies}"
    
