from add_book import add_book
from issue_book import issue_book
from return_book import return_book
from show_book import show_book
from show_issued import show_issued


def library():
    while True:
        print("\n1.add book")
        print("\n2. show book")
        print("\n3. issue book")
        print("\n4.  return book")
        print("\n5. to get issued books")
        print("\n6. exit")
        
        choice = input("enter your choice : ")
        if choice.isdigit():
             if choice=="1": add_book()
             elif choice=="2": show_book()
             elif choice=="3": issue_book()
             elif choice=="4": return_book()
             elif choice=="5": show_issued()
             elif choice =="6":
                print("thank you")
                break
             else:
                print("invalid choice")
        else:
            print("invalid input")    
            
library()            