def calculate_grade(average):
    """Determines the letter grade based on the average score."""
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"

def add_student(student_db):
    """Prompts user for student data and adds it to the database."""
    print("\n--- Add New Student ---")
    name = input("Enter student name: ").strip()
    
    if not name:
        print("❌ Name cannot be empty.")
        return

    if name in student_db:
        print(f"⚠️ '{name}' already exists in the system.")
        return

    marks = []
    print("Enter marks for 3 subjects (0 to 100):")
    
    # Using a structured loop to collect exactly 3 subject marks safely
    subject_count = 1
    while subject_count <= 3:
        try:
            score = float(input(f"  Enter score for Subject {subject_count}: "))
            if 0 <= score <= 100:
                marks.append(score)
                subject_count += 1
            else:
                print("❌ Invalid range! Marks must be between 0 and 100.")
        except ValueError:
            print("❌ Invalid input! Please enter a valid number.")

    # Save the list of marks into our dictionary using the name as the key
    student_db[name] = marks
    print(f"✅ Successfully added records for {name}!")

def display_all_students(student_db):
    """Calculates metrics on the fly and displays all student records."""
    print("\n--- Student Records Report ---")
    if not student_db:
        print("No student records found in the system.")
        return

    # Print a neat header for our table view
    print(f"{'Name':<15} | {'Scores':<20} | {'Average':<10} | {'Grade':<5}")
    print("-" * 58)

    for name, marks in student_db.items():
        # Calculate individual metrics using basic built-in math functions
        total = sum(marks)
        count = len(marks)
        average = total / count
        grade = calculate_grade(average)
        
        # Format the numbers safely for display
        scores_str = ", ".join(str(int(m)) for m in marks)
        print(f"{name:<15} | {scores_str:<20} | {average:<10.2f} | {grade:<5}")

def main():
    """Main function containing the menu loop routing system actions."""
    # Our master database (nested structure: strings mapping to lists)
    student_db = {
        "Alice": [85.0, 92.0, 78.0],
        "Bob": [70.0, 64.0, 81.0]
    }
    
    while True:
        print("\n===== STUDENT GRADE MANAGEMENT SYSTEM =====")
        print("1. Add New Student Record")
        print("2. View All Student Records")
        print("3. Exit System")
        
        choice = input("Select an option (1-3): ").strip()
        
        if choice == "1":
            add_student(student_db)
        elif choice == "2":
            display_all_students(student_db)
        elif choice == "3":
            print("\nShutting down system. Have a great day!")
            break
        else:
            print("❌ Invalid choice. Please select 1, 2, or 3.")

if __name__ == "__main__":
    main()