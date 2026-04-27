import math
from datetime import datetime

# Dictionary to store book inventory: { "Book Name": Quantity }
books_db = {
    "Python Programming": 5,
    "Data Science Handbook": 3,
    "Clean Code": 2
}

# Dictionary to store issued records: { "Book Name": { "student": str, "date": str, "duration": int } }
issued_records = {}

def add_book():
    print("\n--- ➕ Add New Book ---")
    name = input("Enter the Book Name: ").strip().title()
    qty = int(input(f"Enter quantity for '{name}': "))
    
    if name in books_db:
        books_db[name] += qty
    else:
        books_db[name] = qty
    print(f"✅ Success: {qty} copies of '{name}' added to inventory.")

def show_books():
    print("\n--- 📚 Library Inventory ---")
    if not books_db:
        print("Empty: No books available in the library.")
    else:
        print(f"{'Book Name':<30} | {'Stock':<10}")
        print("-" * 45)
        for name, qty in books_db.items():
            print(f"{name:<30} | {qty:<10}")

def issue_book():
    show_books()
    print("\n--- 📝 Issue a Book ---")
    name = input("Enter the Book Name to issue: ").strip().title()
    
    if name in books_db and books_db[name] > 0:
        student = input("Enter Student Name: ").strip()
        issue_date = datetime.now().strftime("%Y-%m-%d")
        try:
            days = int(input("Issue duration (number of days): "))
            
            # Update Dictionaries
            books_db[name] -= 1
            issued_records[name] = {
                "student": student,
                "date": issue_date,
                "duration": days
            }
            print(f"\n✅ Book '{name}' issued to {student} on {issue_date} for {days} days.")
        except ValueError:
            print("❌ Error: Please enter a valid number for days.")
    else:
        print(f"❌ Error: '{name}' is not available in stock.")

def calculate_fine(overdue_days):
    """
    Calculates fine based on factorial-style multipliers per week.
    Week 1: 10/day (10 * 1)
    Week 2: 20/day (10 * 2)
    Week 3: 60/day (10 * 2 * 3)
    """
    if overdue_days <= 0:
        return 0
    
    # Determine which week the user is in (1-7 days = Week 1)
    week_number = math.ceil(overdue_days / 7)
    
    # Multiplier is the factorial of the week number
    multiplier = math.factorial(week_number)
    daily_rate = 10 * multiplier
    
    return overdue_days * daily_rate

def return_book():
    print("\n--- 🔄 Return a Book ---")
    name = input("Enter the name of the book being returned: ").strip().title()
    
    if name in issued_records:
        record = issued_records[name]
        print(f"Record found for {record['student']}.")
        
        try:
            actual_days = int(input(f"How many days has the student actually kept the book? "))
            allowed_days = record['duration']
            
            fine = 0
            if actual_days > allowed_days:
                overdue = actual_days - allowed_days
                fine = calculate_fine(overdue)
                print(f"⚠️ OVERDUE: {overdue} day(s) late.")
                print(f"💰 Total Fine Applied: {fine} Rs")
            else:
                print("✅ Returned on time. No fine applied.")

            # Update Dictionaries
            books_db[name] = books_db.get(name, 0) + 1
            del issued_records[name]
            print(f"✅ Library record updated: '{name}' is back in stock.")
            
        except ValueError:
            print("❌ Error: Invalid input for days.")
    else:
        print("❌ Error: No record found for this book being issued.")