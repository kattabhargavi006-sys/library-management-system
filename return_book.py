from db import cursor, con
from datetime import date
from fine import calculate_fine

def return_book():

    issue_id = int(input("Enter Issue ID: "))

    query = """
    SELECT due_date, book_id
    FROM issued_books
    WHERE issue_id = %s
    """

    cursor.execute(query, (issue_id,))

    result = cursor.fetchone()

    due_date = result[0]
    book_id = result[1]

    fine = calculate_fine(due_date)

    return_query = """
    UPDATE issued_books
    SET return_date=%s, fine=%s
    WHERE issue_id=%s
    """

    values = (date.today(), fine, issue_id)

    cursor.execute(return_query, values)

    update_book = """
    UPDATE books
    SET quantity = quantity + 1
    WHERE book_id = %s
    """

    cursor.execute(update_book, (book_id,))

    con.commit()

    print("Book Returned Successfully")
    print("Fine:", fine)