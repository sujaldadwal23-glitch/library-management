from utils import issued_books
def show_issued():
    if issued_books=={}:
        print("no book is issued yet")
    else:
        print("issued books are" )    
        for book_name in issued_books:

            print("book name :", book_name)
            print("student  :", issued_books[book_name]["student"])
            print("copies   :", issued_books[book_name]["copies"])
            print("days     :", issued_books[book_name]["days"])
            print()
    