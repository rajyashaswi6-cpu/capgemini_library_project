#database
books=[]
issued_books=[]
#functions
def add_book():
    name=input('enter book name:')
    books.append(name)
    print('book added successfully')
def show_books():
    if len(books)==0:
        print('no books available')
    else:
        print('available books:')
        for book in books:
            print(book)
def issue_book():
    if len(books)==0:
        print('no books available')
    else:
        show_books()
        name=input('enter book name to issue:')
        if name in books:
            books.remove(name)
            issued_books.append(name)
            print('book issued successfully')
        else:
            print('book not available')
   

def return_book():
    name=input('enter book name to return:')
    if name in issued_books:
        issued_books.remove(name)
        books.append(name)
        print('name, returned successfully')
    else:
        print('name,book not issued')
def library():
    while true:
        print('menu')
        print("1.add book")
        print('2.show books')
        print('3.issue books')
        print('4.return book')
        print('5.exist')
        choice=int(input('enter your choice'))
        if choice==1:
            add_book()
        elif choice==2:           
            show_books()
        elif choice==3:            
            issue_book()
        elif choice==4:            
            return_book()
        elif choice==5: 
            print('thank you for using library management system  ')          
            break
        else:           
            print('invalid choice')   
library()       