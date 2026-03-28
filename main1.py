#Library Management System
#Outline:
#Write a program to create a menu-driven Library 
# Management System that can do these four tasks -
#  display a book, lend or return a book and add a book. 
# Make use of OOPs concepts, loops and conditional statements 
# wherever required.
class library:
    def __init__(self,book_list,name):
        self.book_list=book_list
        self.name=name
        self.lend_books={}
    def display_books(self):
        print('we have the following books in our library')
        for books in self.book_list:
                print(books)
    def give_books(self,book_name,username):
        if book_name not in self.lend_books.keys():
            self.lend_books.update({book_name:username})
            print("database has been updated you can now take the book")
        else:
            print("sorry,the book is not available you can take it some other time")
    def adding_book(self,book_name):
        self.book_list.append(book_name)
    def returning_book(self,book_name):
        self.lend_books.pop(book_name)




books=library(['harry potter','megamonsters','wimpy kid','big history','the enchanted forest'],'hareems library')
while True:
    print("welcome to my library! enter your choice below")
    print("1.display books")
    print("2.lend a book")
    print("3.add a book")
    print("4.return a book")
    choice=int(input("enter your choice here  1,2,3 or 4?"))
    if choice not in [1,2,3,4]:
        print("please enter a valid option")
        continue
    elif choice==1:
        books.display_books()
    elif choice==2:
         bs=input('enter the name of the book whihc you want to borrow?')
         user_name=input("please enter your name:")
         books.give_books(bs,user_name)
    elif choice==3:
        add_book=input('enter the name of the book you want to add:')
        books.adding_book(add_book)
    elif choice==4:
        r_book=input("enter the name of the book you want to return")
        books.returning_book(r_book)
