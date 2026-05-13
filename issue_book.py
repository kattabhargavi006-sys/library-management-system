from db import cursor, con
from datetime import date, timedelta

def issue_book():

    student_id = int(input("Enter Student ID: "))
    book_id = int(input("Enter Book ID: "))

    issue_date = date.today()
    due_date = issue_date + timedelta(days=7)

    query = """
    INSERT INTO issued_books(student_id, book_id, issue_date, due_date)
    VALUES(%s, %s, %s, %s)
    """

    values = (student_id, book_id, issue_date, due_date)

    cursor.execute(query, values)

    update_query = """
    UPDATE books
    SET quantity = quantity - 1
    WHERE book_id = %s
    """

    cursor.execute(update_query, (book_id,))

    con.commit()

    print("Book Issued Successfully")