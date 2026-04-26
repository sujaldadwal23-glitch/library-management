from utils import book
def show_book():
    if book=={}:
        print("no book is available now")
    else:
        print("these are the following books available in our library ")
        for i in book :
            print(i,":",book[i])
            
