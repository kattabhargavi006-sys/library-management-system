from db import cursor

def search_book():

    name = input("Enter Book Name: ")

    query = "SELECT * FROM books WHERE book_name=%s"

    cursor.execute(query, (name,))

    result = cursor.fetchall()

    for row in result:
        print(row)