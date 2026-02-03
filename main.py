from library import Library
lib=Library()

while True:
    print("Library Management System")
    print("1. Add Book")
    print("2. Display Book")
    print("3. Register Member")
    print("4. Borrow Book")
    print("5. Return Book")
    print("6.Exit")
    
    choice=int(input("enter choice"))
    
    if choice==1:
        book_id=input("Book ID:")
        title=input("Title:")
        author=input("Author:")
        copies=int(input("Copies:"))
        lib.add_book(book_id,title,author,copies)
        
    elif choice==2:
        lib.display_books()
        
    elif choice==3:
        member_id=input("Member ID:")
        name=input("Name:")
        lib.register_member(member_id,name)
        
    elif choice==4:
        member_id=input("Member ID:")
        book_id=input("Book ID:")
        lib.borrow_book(member_id,book_id)
        
    elif choice==5:
        member_id=input("Member ID:")
        book_id=input("BookID:")
        lib.return_book(member_id,book_id)
        
    elif choice==6:
        print("Thank You! Exiting...")
        break    
    
    else:
        print("Inavalid choice! Try again.")