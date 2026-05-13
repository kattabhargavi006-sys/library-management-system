from add_book import add_book
from register_student import register_student
from search_book import search_book
from issue_book import issue_book
from return_book import return_book

while True:

    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add Book")
    print("2. Register Student")
    print("3. Search Book")
    print("4. Issue Book")
    print("5. Return Book")
    print("6. Exit")

    choice = int(input("Enter Choice: "))

    if choice == 1:
        add_book()

    elif choice == 2:
        register_student()

    elif choice == 3:
        search_book()

    elif choice == 4:
        issue_book()

    elif choice == 5:
        return_book()

    elif choice == 6:
        print("Thank You")
        break

    else:
        print("Invalid Choice")