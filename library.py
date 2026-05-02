book = []
issued_book = []

def add_book():
    name = input("Enter the name of the book: ").strip()
    if not name:
        print("Invalid book name.")
        return
    book.append(name)
    print(name, "is added")

def show_book():
    if len(book) == 0:
        print("No books available")
    else:
        print("\nAvailable books:")
        for b in book:
            print("-", b)

def borrow_book():
    name = input("Enter the book you want to borrow: ").strip()
    if name in book:
        issued_book.append(name)
        book.remove(name)
        print(name, "is issued")
    else:
        print(name, "book is not available")

def return_book():
    name = input("Enter the book you want to return: ").strip()
    if name in issued_book:
        issued_book.remove(name)
        book.append(name)
        print(name, "is returned")
    else:
        print(name, "is not issued")

def library():
    while True:
        print("\n===== MENU =====")
        print("1. Add Book")
        print("2. Show Books")
        print("3. Borrow Book")
        print("4. Return Book")
        print("5. Exit")
        
        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        if choice == 1:
            add_book()
        elif choice == 2:
            show_book()
        elif choice == 3:   
            borrow_book()
        elif choice == 4:
            return_book()
        elif choice == 5:
            print("Thank you! Visit again")
            break
        else:
            print("Invalid choice")

library()