from datetime import date

def calculate_age(birth_year):
    current_year = date.today().year
    return current_year - birth_year

year = int(input("Enter your birth year: "))
print("You are", calculate_age(year), "years old.")
