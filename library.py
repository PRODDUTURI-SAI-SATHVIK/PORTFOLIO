def borrow(library,dict):
    book = input('enter the book you want to borrow: ')
    for i in library:
        if i.lower() == book.lower():
            library[i] -= 1
    if book.lower() in dict:
        dict[book]+=1
    else:
        dict[book] = 1
def returnn(dict,library):
    user = input('do you want to return the book: ')
    if user.lower() == 'yes':
        books = input('enter the book you want to return: ')
        for i in library:
            if i.lower() == books.lower():
                library[i] += 1
                dict[books] -= 1
    else:
       exit()

def fine():
    days = int(input("enter the days delayed while returning book: "))
    no_of_books = int(input("enter no_of books taken: "))
    if 0 <= days <= 7:
        print('no fine')
    elif 7 <= days <= 14:
        print(f'{days - 7 * 12 * no_of_books} is your fine for {days}')
    else:
        print(f'{days - 7 * 15 * no_of_books} is your fine for {days}')
def library_management():
    print('welcome to library management')
    library = {"Dune": 5, "The Hobbit": 4, "Ender's Game": 7, "Neuromancer": 3, "The Book Thief": 6,
               "The Nightingale": 9}
    dict = {}
    print(f'available books in library : {library}')
    borrow(library,dict)
    print(f'current status of library is {library}')
    print(f'you borrowed book of {dict}')
    returnn(dict,library)
    print(f'current status of library is {library}')
    fine()
library_management()