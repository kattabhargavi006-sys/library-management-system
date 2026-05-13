from db import cursor, con

def add_book():

    name = input("Enter Book Name: ")
    author = input("Enter Author Name: ")
    category = input("Enter Category: ")
    quantity = int(input("Enter Quantity: "))

    query = """
    INSERT INTO books(book_name, author, category, quantity)
    VALUES(%s, %s, %s, %s)
    """

    values = (name, author, category, quantity)

    cursor.execute(query, values)
    con.commit()

    print("Book Added Successfully")