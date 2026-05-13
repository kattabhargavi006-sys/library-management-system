from db import cursor, con

def register_student():

    name = input("Enter Student Name: ")
    department = input("Enter Department: ")
    phone = input("Enter Phone Number: ")

    query = """
    INSERT INTO students(student_name, department, phone)
    VALUES(%s, %s, %s)
    """

    values = (name, department, phone)

    cursor.execute(query, values)
    con.commit()

    print("Student Registered Successfully")