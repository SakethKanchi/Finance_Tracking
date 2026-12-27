from datetime import datetime

DATE_FORMAT = "%d-%m-%Y"
CATEGORIES = {"I": "Income", "E": "Expense"}

def get_date(prompt, blank_value=None):
    while True:
        date_str = input(prompt)
        if blank_value is not None and not date_str:
            return blank_value
        try:
            return datetime.strptime(date_str, DATE_FORMAT).strftime(DATE_FORMAT)
        except ValueError:
            print("Invalid Date format. Enter the date in dd-mm-YYYY format ⚠️")

def get_amount():
    while True:
        try:
            amount = float(input("Enter the amount: "))
            if amount <= 0:
                raise ValueError("Amount must be greater than zero.")
            return amount
        except ValueError as error:
            print(error)


def get_category():
    category = input("Enter the category ('I' for Income or 'E' for Expense): ").upper()
    if category in CATEGORIES:
        return CATEGORIES[category]
    print("Invalid Category. Please enter 'I' for Income or 'E' for Expense .")

def get_description():
    return input("Enter a description: ")