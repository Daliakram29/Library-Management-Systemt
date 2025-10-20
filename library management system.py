
class Library:
    def __init__(self):
        self.books =[] #list of books objects
        self.users=[] #list of user objects

    def add_book(self, book): # we write book not book_name because we'll be adding a Book object, not just a name
        self.books.append(book)

    def search_book_by_title(self, title):
        for book in self.books:
            if title.lower() in book.title.lower():
                return book #if there is "else" inside the loop, python checks the first book only
        print("Not available")
        return None

    def add_user(self, user):
        self.users.append(user)

    def borrow_book(self, user_id, title):
        # find the user
        user =None
        for u in self.users:
            if u.user_id == user_id:
                user=u
                break
        if user is None:
            print("User not found.")
            return False
        #find the book
        book =self.search_book_by_title(title)
        if not book:
            print("Book not found.")
            return False
        #check availability
        if not book.available:
            print("Book is already borrowed.")
            return False
        #borrow process
        book.mark_as_borrowed()
        user.borrow_book(book)
        print(f"{user.name} borrowed '{book.title}'. ")
        return True

    def return_book(self, user_id, title):
        user=None
        for u in self.users:
          if u.user_id == user_id:
             user = u
             break
        if user is None: #must be out of the loop, as python will print"user not found" right after chcecking the first user/ even if the matching user was later in the list.
            print("User not found.")
            return False
        book = self.search_book_by_title(title)
        if not book:
            print("Book not found.")
            return False

        if book not in user.borrowed_books:
            print("This user didn't borrow that book.")
            return False

        book.mark_as_returned()
        user.return_book(book)
        print(f"{user.name}  returned '{book.title}'. ")
        return True

    def view_all_books(self):
        for book in self.books:
            print(f"{book.title} by {book.author}")

    def find_user_by_id(self, user_id):
        """Helper function to find a user by their ID."""
        for user in self.users:
            if user.user_id == user_id:
                return user
        return None




class Book:
    def __init__(self,title,  author,  isbn, available=True):
        self.title= title
        self.author =author
        self.isbn= isbn
        self.available =available

    def mark_as_borrowed(self):
        self.available= False

    def mark_as_returned(self):
        self.available = True

    #def search_book_by_title(self, title):  #book helper funcetion =>book=self.search_book_by_title(title)
        #for book in self.books:
           # if book.title == title:
             #   return book

       # return None

    def __str__(self):
        status= "Available" if self.available else "Borrowed"
        return f"{self.title} - {self.author} (ISBN: {self.isbn}) [{status}]"


class User:
    def __init__(self, name, user_id):
        self.name = name
        self.user_id= user_id
        self.borrowed_books=[] #stores book the user borrowed


    def borrow_book(self, book):
        self.borrowed_books.append(book)

    def return_book(self, book):
        if book in self.borrowed_books:
            self.borrowed_books.remove(book)

    def view_borrowed_books(self):
        if not self.borrowed_books:
            print("No borrowed books.")

        else:
            for book in self.borrowed_books:
                print(f"- {book.title} by {book.author}")

   #def fine_user_by_id(self, user_id):  #user helper function => user=self.find_user_by_id(user_id)
       # for user in self.users:
         #   if user.user_id ==user_id:
           #     return user
       # return None



library=Library()

while True:
    print("Welcome to the Library Management System.")
    message="""
    1. View all books
    2. Add books
    3. Search for a book by title
    4. Borrow a book
    5. Return a book
    6. View borrowed books
    7. Add new User
    8. Exit
    """
    print(message)

    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Please enter a number from 1 to 8: ")
        continue

    match choice:
        case 1:
            library.view_all_books()
            print(book)
        case 2:
            title = input("Book title: ").strip()
            author = input("Author: ").strip()
            isbn = input("ISBN: ").strip()
            book = Book(title, author, isbn) #available=True by default
            library.add_book(book)
            print("Book added.")
        case 3:
            title = input("Enter title to search: ").strip()
            book = library.search_book_by_title(title)
            if book:
                print(book) #we didn't write "else:" as we already prints "not available" in search method

        case 4:
            try:
                user_id = int(input("User ID: "))
            except ValueError:
                print("User ID must be a number.")
                continue
            title =input("Book title to borrow: ").strip()
            library.borrow_book(user_id, title)


        case 5:
            try:
                user_id = int(input("User ID: "))
            except ValueError:
                print("User ID must be a number.")
                continue
            title = input("Book title to return: ").strip()
            library.return_book(user_id, title)

        case 6:
            #view borrowed books (user action)
            try:
                user_id = int(input("User ID: "))
            except ValueError:
                print("User ID must be a number.")
                continue
            #find the user (helper preferred, or loop)
            user =None
            for u in library.users:
                if u.user_id == user_id:
                    user=u
                    break
            if user is None:
                print("User not found.")
            else:
                user.view_borrowed_books()

        case 7:
            name = input("User name: ").strip()
            try:
                user_id =int(input("User ID (number): "))
            except ValueError:
                print("User ID must be a number.")
                continue
            user = User(name, user_id)
            library.add_user(user)
            print("User added.")


        case 8:
            print("Thank you for using Library Management System.")
            break
        case _:
            print("Invalid choice. Please try again.")

