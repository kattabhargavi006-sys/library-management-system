from datetime import date

def calculate_fine(due_date):

    today = date.today()

    if today > due_date:

        extra_days = (today - due_date).days
        fine = extra_days * 5

        return fine

    return 0