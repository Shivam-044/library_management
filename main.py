from library_pkg import logic

def main_menu():
    while True:
        print("\n" + "="*30)
        print("  LIBRARY MANAGEMENT SYSTEM")
        print("="*30)
        print("1. ➕ Add Books")
        print("2. 🔍 View Inventory")
        print("3. 📖 Issue Book")
        print("4. 🔙 Return Book")
        print("5. 🚪 Exit")
        print("-" * 30)
        
        try:
            choice = int(input("Enter choice (1-5): "))
            
            if choice == 1:
                logic.add_book()
            elif choice == 2:
                logic.show_books()
            elif choice == 3:
                logic.issue_book()
            elif choice == 4:
                logic.return_book()
            elif choice == 5:
                print("\nThanks for your kind visit. Have a great day! 👋")
                break
            else:
                print("❌ Invalid choice! Please select between 1 and 5.")
        except ValueError:
            print("❌ Invalid input! Please enter a numeric choice.")

if __name__ == "__main__":
    main_menu()