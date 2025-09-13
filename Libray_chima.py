# Library Manager - Campus Book Rental and Inventory System
# Capstone Project: A comprehensive CLI-based library management application
# Author: Chima Ojini
# Date: September 8, 2025

from datetime import datetime, timedelta

"""
==============================================================================
                            DATA STRUCTURES & STORAGE
==============================================================================
"""

# Main inventory storage - each book has a unique ID as key
books_inventory = {
    "BK001": {
        "title": "Python Programming Fundamentals",
        "author": "Jane Joy",
        "genre": "Programming",
        "isbn": "978-1234567890",
        "total_copies": 5,
        "available_copies": 3,
        "checkout_count": 15,
        "date_added": "2024-01-15"
    },
    "BK002": {
        "title": "Data Structures and Algorithms",
        "author": "Chima Johnson",
        "genre": "Computer Science",
        "isbn": "978-0987654321",
        "total_copies": 3,
        "available_copies": 1,
        "checkout_count": 22,
        "date_added": "2024-02-10"
    },
    "BK003": {
        "title": "Introduction to Machine Learning",
        "author": "chioma Davis",
        "genre": "Artificial Intelligence",
        "isbn": "978-1122334455",
        "total_copies": 4,
        "available_copies": 4,
        "checkout_count": 8,
        "date_added": "2024-03-05"
    }
}

# Transaction records storage
transactions = {
    "TXN001": {
        "book_id": "BK001",
        "student_id": "STU12345",
        "student_name": "Alice Joy",
        "checkout_date": "2024-09-01",
        "due_date": "2024-09-15",
        "return_date": None,
        "fine_amount": 0.0,
        "status": "active"
    },
    "TXN002": {
        "book_id": "BK002",
        "student_id": "STU67890",
        "student_name": "Bob Smith",
        "checkout_date": "2024-08-20",
        "due_date": "2024-09-03",
        "return_date": "2024-09-02",
        "fine_amount": 0.0,
        "status": "returned"
    }
}

# Configuration constants
LOAN_PERIOD_DAYS = 14
DAILY_FINE_RATE = 1.0
MAX_BOOKS_PER_STUDENT = 3

# Counter for generating unique IDs
book_counter = 4  # Next book will be BK004
transaction_counter = 3  # Next transaction will be TXN003

"""
==============================================================================
                               HELPER FUNCTIONS
==============================================================================
"""

def generate_book_id():
    """Generate unique book ID"""
    global book_counter
    book_id = f"BK{book_counter:03d}"
    book_counter += 1
    return book_id

def generate_transaction_id():
    """Generate unique transaction ID"""
    global transaction_counter
    txn_id = f"TXN{transaction_counter:03d}"
    transaction_counter += 1
    return txn_id

def get_current_date():
    """Get current date in YYYY-MM-DD format"""
    return datetime.now().strftime("%Y-%m-%d")

def calculate_due_date(checkout_date, loan_days=LOAN_PERIOD_DAYS):
    """Calculate due date based on checkout date"""
    checkout = datetime.strptime(checkout_date, "%Y-%m-%d")
    due_date = checkout + timedelta(days=loan_days)
    return due_date.strftime("%Y-%m-%d")

def calculate_fine(due_date, return_date=None):
    """Calculate fine amount for overdue books"""
    if return_date is None:
        return_date = get_current_date()
    
    due = datetime.strptime(due_date, "%Y-%m-%d")
    returned = datetime.strptime(return_date, "%Y-%m-%d")
    
    overdue_days = (returned - due).days
    return max(0, overdue_days * DAILY_FINE_RATE)

def book_exists(book_id):
    """Check if book exists in inventory"""
    return book_id in books_inventory

def format_currency(amount):
    """Format currency for display"""
    return f"${amount:.2f}"

def format_book_details(book_id):
    """Format book details for display"""
    if not book_exists(book_id):
        return "Book not found"
    
    book = books_inventory[book_id]
    return (
        f"\n{'='*50}\n"
        f"Book ID: {book_id}\n"
        f"Title: {book['title']}\n"
        f"Author: {book['author']}\n"
        f"Genre: {book['genre']}\n"
        f"ISBN: {book['isbn']}\n"
        f"Total Copies: {book['total_copies']}\n"
        f"Available Copies: {book['available_copies']}\n"
        f"Times Checked Out: {book['checkout_count']}\n"
        f"Date Added: {book['date_added']}\n"
        f"{'='*50}"
    )

"""
==============================================================================
                          INVENTORY MANAGEMENT MODULE
==============================================================================
"""

def add_book():
    """Add a new book to the inventory"""
    print("\n" + "="*60)
    print("           ADD NEW BOOK TO INVENTORY")
    print("="*60)
    
    try:
        # Get book information from user
        title = input("Enter book title: ").strip()
        if not title:
            print("Error: Title cannot be empty")
            return
        
        author = input("Enter author name: ").strip()
        if not author:
            print("Error: Author name cannot be empty")
            return
        
        genre = input("Enter genre: ").strip()
        if not genre:
            print("Error: Genre cannot be empty")
            return
        
        isbn = input("Enter ISBN: ").strip()
        if not isbn:
            print("Error: ISBN cannot be empty")
            return
        
        total_copies = int(input("Enter total number of copies: ").strip())
        if total_copies <= 0:
            print("Error: Total copies must be greater than 0")
            return
        
        # Generate unique book ID and add to inventory
        book_id = generate_book_id()
        books_inventory[book_id] = {
            "title": title,
            "author": author,
            "genre": genre,
            "isbn": isbn,
            "total_copies": total_copies,
            "available_copies": total_copies,
            "checkout_count": 0,
            "date_added": get_current_date()
        }
        
        print(f"\nSuccess: Book '{title}' added successfully with ID: {book_id}")
        print(format_book_details(book_id))
        
    except ValueError:
        print("Error: Please enter valid numeric values for copies")
    except Exception as e:
        print(f"Error occurred while adding book: {str(e)}")

def search_books():
    """Search books by title, author, or genre"""
    print("\n" + "="*60)
    print("                  SEARCH BOOKS")
    print("="*60)
    
    if not books_inventory:
        print("No books available in inventory")
        return
    
    print("Search options:")
    print("1. Search by Title")
    print("2. Search by Author")
    print("3. Search by Genre")
    print("4. Search by Book ID")
    
    try:
        choice = int(input("\nSelect search option (1-4): ").strip())
        search_term = input("Enter search term: ").strip().lower()
        
        if not search_term:
            print("Error: Search term cannot be empty")
            return
        
        found_books = []
        
        # Search based on user choice
        for book_id, book_data in books_inventory.items():
            if choice == 1 and search_term in book_data['title'].lower():
                found_books.append(book_id)
            elif choice == 2 and search_term in book_data['author'].lower():
                found_books.append(book_id)
            elif choice == 3 and search_term in book_data['genre'].lower():
                found_books.append(book_id)
            elif choice == 4 and search_term in book_id.lower():
                found_books.append(book_id)
        
        # Display results
        if found_books:
            print(f"\nFound {len(found_books)} book(s):")
            for book_id in found_books:
                print(format_book_details(book_id))
        else:
            print(f"No books found matching '{search_term}'")
    
    except ValueError:
        print("Error: Please enter a valid option number")

def display_all_books():
    """Display all books in inventory"""
    print("\n" + "="*100)
    print("                                    COMPLETE INVENTORY")
    print("="*100)
    
    if not books_inventory:
        print("No books available in inventory")
        return
    
    # Display header
    print(f"{'Book ID':<10} {'Title':<30} {'Author':<20} {'Available/Total':<15} {'Genre':<15}")
    print("-" * 100)
    
    # Display each book
    for book_id, book_data in sorted(books_inventory.items()):
        availability = f"{book_data['available_copies']}/{book_data['total_copies']}"
        print(f"{book_id:<10} {book_data['title'][:29]:<30} {book_data['author'][:19]:<20} {availability:<15} {book_data['genre'][:14]:<15}")
    
    # Display summary
    total_copies = sum(book['total_copies'] for book in books_inventory.values())
    available_copies = sum(book['available_copies'] for book in books_inventory.values())
    borrowed_copies = total_copies - available_copies
    
    print(f"\nTotal books: {len(books_inventory)}")
    print(f"Total copies: {total_copies}")
    print(f"Available: {available_copies}")
    print(f"Borrowed: {borrowed_copies}")

"""
==============================================================================
                           ORDER PROCESSING MODULE
==============================================================================
"""

def checkout_book():
    """Process book checkout"""
    print("\n" + "="*60)
    print("                BOOK CHECKOUT PROCESS")
    print("="*60)
    
    # Get student information
    student_id = input("Enter Student ID: ").strip().upper()
    if not student_id:
        print("Error: Student ID cannot be empty")
        return
    
    student_name = input("Enter Student Name: ").strip()
    if not student_name:
        print("Error: Student name cannot be empty")
        return
    
    # Check borrowing limit
    active_borrowings = sum(1 for txn in transactions.values() 
                          if txn['student_id'] == student_id and txn['status'] == 'active')
    
    if active_borrowings >= MAX_BOOKS_PER_STUDENT:
        print(f"Error: Student has reached maximum borrowing limit ({MAX_BOOKS_PER_STUDENT} books)")
        return
    
    book_id = input("Enter Book ID to checkout: ").strip().upper()
    
    # Validate book availability
    if not book_exists(book_id):
        print(f"Error: Book with ID '{book_id}' does not exist")
        return
    
    book = books_inventory[book_id]
    
    if book['available_copies'] <= 0:
        print(f"Error: Book '{book['title']}' is currently not available")
        return
    
    # Check if student already has this book
    for txn in transactions.values():
        if (txn['student_id'] == student_id and 
            txn['book_id'] == book_id and 
            txn['status'] == 'active'):
            print("Error: Student already has this book checked out")
            return
    
    try:
        # Create transaction
        transaction_id = generate_transaction_id()
        checkout_date = get_current_date()
        due_date = calculate_due_date(checkout_date)
        
        transactions[transaction_id] = {
            "book_id": book_id,
            "student_id": student_id,
            "student_name": student_name,
            "checkout_date": checkout_date,
            "due_date": due_date,
            "return_date": None,
            "fine_amount": 0.0,
            "status": "active"
        }
        
        # Update inventory
        book['available_copies'] -= 1
        book['checkout_count'] += 1
        
        # Display confirmation
        print(f"\nSUCCESS: Book checked out successfully!")
        print(f"Transaction ID: {transaction_id}")
        print(f"Book: {book['title']}")
        print(f"Student: {student_name} ({student_id})")
        print(f"Checkout Date: {checkout_date}")
        print(f"Due Date: {due_date}")
        
    except Exception as e:
        print(f"Error occurred during checkout: {str(e)}")

def return_book():
    """Process book return"""
    print("\n" + "="*60)
    print("                BOOK RETURN PROCESS")
    print("="*60)
    
    # Search for transaction
    search_value = input("Enter Student ID or Transaction ID: ").strip().upper()
    
    if not search_value:
        print("Error: Search value cannot be empty")
        return
    
    # Find matching active transactions
    matching_transactions = []
    
    for txn_id, txn_data in transactions.items():
        if txn_data['status'] == 'active':
            if (txn_id == search_value or txn_data['student_id'] == search_value):
                matching_transactions.append((txn_id, txn_data))
    
    if not matching_transactions:
        print(f"No active transactions found for '{search_value}'")
        return
    
    # If multiple transactions, let user select
    if len(matching_transactions) > 1:
        print(f"\nFound {len(matching_transactions)} active transactions:")
        for i, (txn_id, txn_data) in enumerate(matching_transactions, 1):
            book_title = books_inventory[txn_data['book_id']]['title']
            print(f"{i}. {txn_id} - {book_title} - {txn_data['student_name']}")
        
        try:
            selection = int(input("Select transaction number: ").strip()) - 1
            if 0 <= selection < len(matching_transactions):
                transaction_id, transaction = matching_transactions[selection]
            else:
                print("Invalid selection")
                return
        except ValueError:
            print("Please enter a valid number")
            return
    else:
        transaction_id, transaction = matching_transactions[0]
    
    # Process return
    return_date = get_current_date()
    fine_amount = calculate_fine(transaction['due_date'], return_date)
    
    # Update transaction
    transaction['return_date'] = return_date
    transaction['fine_amount'] = fine_amount
    transaction['status'] = 'returned'
    
    # Update inventory
    book_id = transaction['book_id']
    books_inventory[book_id]['available_copies'] += 1
    
    # Display confirmation
    book_title = books_inventory[book_id]['title']
    print(f"\nSUCCESS: Book returned successfully!")
    print(f"Transaction ID: {transaction_id}")
    print(f"Book: {book_title}")
    print(f"Student: {transaction['student_name']} ({transaction['student_id']})")
    print(f"Due Date: {transaction['due_date']}")
    print(f"Return Date: {return_date}")
    
    if fine_amount > 0:
        print(f"OVERDUE FINE: {format_currency(fine_amount)}")
    else:
        print("No fine - returned on time!")

def view_student_history():
    """View student borrowing history"""
    print("\n" + "="*60)
    print("            STUDENT BORROWING HISTORY")
    print("="*60)
    
    student_id = input("Enter Student ID: ").strip().upper()
    
    if not student_id:
        print("Error: Student ID cannot be empty")
        return
    
    # Find student transactions
    student_transactions = [(txn_id, txn_data) for txn_id, txn_data in transactions.items() 
                          if txn_data['student_id'] == student_id]
    
    if not student_transactions:
        print(f"No transaction history found for student ID: {student_id}")
        return
    
    # Display summary
    student_name = student_transactions[0][1]['student_name']
    active_count = sum(1 for _, txn in student_transactions if txn['status'] == 'active')
    total_fines = sum(txn['fine_amount'] for _, txn in student_transactions)
    
    print(f"\nStudent: {student_name} ({student_id})")
    print(f"Total transactions: {len(student_transactions)}")
    print(f"Currently borrowed: {active_count}")
    print(f"Total fines: {format_currency(total_fines)}")
    
    # Display transaction history
    print(f"\n{'Transaction ID':<12} {'Book Title':<30} {'Status':<10} {'Due Date':<12} {'Fine':<8}")
    print("-" * 80)
    
    for txn_id, txn_data in sorted(student_transactions, key=lambda x: x[1]['checkout_date'], reverse=True):
        book_title = books_inventory[txn_data['book_id']]['title'][:29]
        status = txn_data['status']
        due_date = txn_data['due_date']
        fine = format_currency(txn_data['fine_amount'])
        
        print(f"{txn_id:<12} {book_title:<30} {status:<10} {due_date:<12} {fine:<8}")

"""
==============================================================================
                              REPORTING MODULE
==============================================================================
"""

def generate_inventory_report():
    """Generate inventory status report"""
    print("\n" + "="*80)
    print("                         INVENTORY STATUS REPORT")
    print("="*80)
    print(f"Report Generated: {get_current_date()}")
    
    if not books_inventory:
        print("No books in inventory")
        return
    
    # Calculate statistics
    total_titles = len(books_inventory)
    total_copies = sum(book['total_copies'] for book in books_inventory.values())
    available_copies = sum(book['available_copies'] for book in books_inventory.values())
    borrowed_copies = total_copies - available_copies
    
    print(f"\nINVENTORY SUMMARY:")
    print(f"   Total book titles: {total_titles}")
    print(f"   Total book copies: {total_copies}")
    print(f"   Available for checkout: {available_copies}")
    print(f"   Currently borrowed: {borrowed_copies}")
    print(f"   Utilization rate: {(borrowed_copies/total_copies*100):.1f}%")
    
    # Low stock alert
    low_stock_books = [book for book in books_inventory.values() 
                      if book['available_copies'] <= 1 and book['available_copies'] > 0]
    
    if low_stock_books:
        print(f"\nLOW STOCK ALERT ({len(low_stock_books)} books):")
        for book in low_stock_books:
            print(f"   {book['title']} - Only {book['available_copies']} copy available")
    
    # Out of stock
    out_of_stock = [book for book in books_inventory.values() if book['available_copies'] == 0]
    
    if out_of_stock:
        print(f"\nOUT OF STOCK ({len(out_of_stock)} books):")
        for book in out_of_stock:
            print(f"   {book['title']} - All copies currently borrowed")

def generate_overdue_report():
    """Generate overdue books report"""
    print("\n" + "="*80)
    print("                          OVERDUE BOOKS REPORT")
    print("="*80)
    print(f"Report Generated: {get_current_date()}")
    
    # Find overdue transactions
    current_date = get_current_date()
    overdue_transactions = []
    
    for txn_id, txn_data in transactions.items():
        if txn_data['status'] == 'active':
            due_date = datetime.strptime(txn_data['due_date'], "%Y-%m-%d")
            current = datetime.strptime(current_date, "%Y-%m-%d")
            
            if current > due_date:
                days_overdue = (current - due_date).days
                fine_amount = days_overdue * DAILY_FINE_RATE
                overdue_transactions.append((txn_id, txn_data, days_overdue, fine_amount))
    
    if not overdue_transactions:
        print("\nNo overdue books - All books returned on time!")
        return
    
    print(f"\nOVERDUE BOOKS FOUND: {len(overdue_transactions)}")
    print(f"{'Student ID':<12} {'Student Name':<20} {'Book Title':<30} {'Days Late':<10} {'Fine Due':<10}")
    print("-" * 90)
    
    total_fines = 0
    
    for txn_id, txn_data, days_overdue, fine_amount in sorted(overdue_transactions, key=lambda x: x[2], reverse=True):
        book_title = books_inventory[txn_data['book_id']]['title'][:29]
        student_id = txn_data['student_id']
        student_name = txn_data['student_name'][:19]
        
        print(f"{student_id:<12} {student_name:<20} {book_title:<30} {days_overdue:<10} {format_currency(fine_amount):<10}")
        total_fines += fine_amount
    
    print(f"\nTOTAL FINES DUE: {format_currency(total_fines)}")

def generate_popular_books_report():
    """Generate popular books report"""
    print("\n" + "="*80)
    print("                       POPULAR BOOKS REPORT")
    print("="*80)
    print(f"Report Generated: {get_current_date()}")
    
    if not books_inventory:
        print("No books in inventory")
        return
    
    # Sort books by checkout count
    popular_books = sorted(books_inventory.items(), 
                         key=lambda x: x[1]['checkout_count'], reverse=True)
    
    print(f"\nTOP 10 MOST POPULAR BOOKS:")
    print(f"{'Rank':<5} {'Title':<40} {'Author':<20} {'Checkouts':<10}")
    print("-" * 80)
    
    # Display top books
    for i, (book_id, book_data) in enumerate(popular_books[:10], 1):
        title = book_data['title'][:39]
        author = book_data['author'][:19]
        checkouts = book_data['checkout_count']
        
        print(f"{i:<5} {title:<40} {author:<20} {checkouts:<10}")
    
    # Statistics
    if popular_books:
        most_popular = popular_books[0][1]
        avg_checkouts = sum(book['checkout_count'] for _, book in popular_books) / len(popular_books)
        
        print(f"\nPOPULARITY STATISTICS:")
        print(f"   Most popular: '{most_popular['title']}' with {most_popular['checkout_count']} checkouts")
        print(f"   Average checkouts per book: {avg_checkouts:.1f}")

def generate_transaction_summary():
    """Generate transaction summary report"""
    print("\n" + "="*80)
    print("                     TRANSACTION SUMMARY REPORT")
    print("="*80)
    print(f"Report Generated: {get_current_date()}")
    
    if not transactions:
        print("No transactions recorded")
        return
    
    # Calculate statistics
    total_transactions = len(transactions)
    active_transactions = sum(1 for txn in transactions.values() if txn['status'] == 'active')
    returned_transactions = sum(1 for txn in transactions.values() if txn['status'] == 'returned')
    
    total_fines_collected = sum(txn['fine_amount'] for txn in transactions.values() 
                              if txn['status'] == 'returned')
    
    print(f"\nTRANSACTION OVERVIEW:")
    print(f"   Total transactions: {total_transactions}")
    print(f"   Currently active: {active_transactions}")
    print(f"   Successfully returned: {returned_transactions}")
    
    print(f"\nFINANCIAL SUMMARY:")
    print(f"   Fines collected: {format_currency(total_fines_collected)}")

"""
==============================================================================
                                MAIN MENU SYSTEM
==============================================================================
"""

def display_main_menu():
    """Display main menu"""
    print("\n" + "="*70)
    print("                    LIBRARY MANAGER SYSTEM")
    print("="*70)
    print("INVENTORY MANAGEMENT:")
    print("   1. Add New Book")
    print("   2. Search Books")
    print("   3. Display All Books")
    print()
    print("TRANSACTION MANAGEMENT:")
    print("   4. Checkout Book")
    print("   5. Return Book")
    print("   6. View Student History")
    print()
    print("REPORTS:")
    print("   7. Inventory Report")
    print("   8. Overdue Books Report")
    print("   9. Popular Books Report")
    print("   10. Transaction Summary")
    print()
    print("   0. Exit System")
    print("="*70)

def main():
    """Main program loop"""
    print("Starting Library Manager System...")
    print("System Date:", get_current_date())
    
    while True:
        try:
            display_main_menu()
            
            choice = input("\nEnter your choice (0-10): ").strip()
            
            if not choice.isdigit():
                print("Error: Please enter a valid number")
                continue
            
            choice = int(choice)
            
            # Route to appropriate function
            if choice == 1:
                add_book()
            elif choice == 2:
                search_books()
            elif choice == 3:
                display_all_books()
            elif choice == 4:
                checkout_book()
            elif choice == 5:
                return_book()
            elif choice == 6:
                view_student_history()
            elif choice == 7:
                generate_inventory_report()
            elif choice == 8:
                generate_overdue_report()
            elif choice == 9:
                generate_popular_books_report()
            elif choice == 10:
                generate_transaction_summary()
            elif choice == 0:
                print("\nThank you for using Library Manager!")
                print("Have a great day!")
                break
            else:
                print("Error: Invalid option. Please choose between 0-10")
            
            input("\nPress Enter to continue...")
            
        except KeyboardInterrupt:
            print("\n\nSystem interrupted by user")
            print("Goodbye!")
            break
        except Exception as e:
            print(f"An unexpected error occurred: {str(e)}")

# Program entry point
if __name__ == "__main__":
    main()