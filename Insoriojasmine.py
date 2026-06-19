# Student Record Saver (Beginner Version)

def save_record(name, age, course):
    # Open the file in append mode so new records are added
    with open("student_records.txt", "a") as file:
        file.write(f"{name}, {age}, {course}\n")
    print("Record saved successfully!")

def view_records():
    try:
        with open("student_records.txt", "r") as file:
            print("\n--- Student Records ---")
            for line in file:
                print(line.strip())
    except FileNotFoundError:
        print("No records found yet.")

def main():
    while True:
        print("\nStudent Record Saver")
        print("1. Add Record")
        print("2. View Records")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            name = input("Enter student name: ")
            age = input("Enter student age: ")
            course = input("Enter student course: ")
            save_record(name, age, course)
        elif choice == "2":
            view_records()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.")

# Run the program
main()
