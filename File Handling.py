#project 6 file handling


from datetime import datetime

class JournalManager:
    def __init__(self, filename="journal.txt"):
        self.filename = filename
        
    def add_entry(self):
        try:
            entry = input("Enter your Journal Entry: ")
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            with open(self.filename, "a") as file:
                file.write(f"[{timestamp}] {entry}\n")
            print("Entry added successfully...!")
        except Exception as e:
            print("An error while adding the entry:", e)

    def view_entries(self):
        try:
            with open(self.filename, "r") as file:
                entries = file.readlines()
                
            if entries:
                print("\nYour journal entries:")
                for i, entry in enumerate(entries, 1):
                    print(f"{i}. {entry.strip()}")
            else:
                print("No journal entries found.")
        except FileNotFoundError:
            print("No journal file found. Start by adding a new entry.")
        except Exception as e:
            print("An error occurred while reading entries:", e)

    def search_entries(self):
        try:
            keyword = input("Enter keyword to search: ").lower()
            with open(self.filename, "r") as file:
                entries = file.readlines()
                
            matches = [entry.strip() for entry in entries if keyword in entry.lower()]

            if matches:
                print("\nMatching Entries:\n")
                for i, entry in enumerate(matches, 1):
                    print(f"{i}. {entry}")
            else:
                print(f"No entries found for keyword: {keyword}")
        except FileNotFoundError:
            print("No journal file found. Please add an entry first.")
        except Exception as e:
            print("An error occurred while searching entries:", e)

    def delete_entries(self):
        try:
            confirm = input("Are you sure you want to delete all entries? (yes/no): ").lower()
            if confirm == "yes":
                with open(self.filename, "w"):
                    pass
                print("All journal entries deleted successfully.")
            else:
                print("Delete operation cancelled.")
        except FileNotFoundError:
            print("No journal entries to delete.")
        except Exception as e:
            print("Error while deleting entries:", e)


print("Welcome to Personal Journal Manager!")
jm = JournalManager()

while True:
    print("\nPlease Select an Option:")
    print("1. Add a New Entry")
    print("2. View All Entries")
    print("3. Search for an Entry")
    print("4. Delete All Entries")
    print("5. Exit")

    try:
        choice = int(input("User input: "))
    except ValueError:
        print("Invalid input! Please enter a number.")
        continue

    if choice == 1:
        jm.add_entry()
    elif choice == 2:
        jm.view_entries()
    elif choice == 3:
        jm.search_entries()
    elif choice == 4:
        jm.delete_entries()
    elif choice == 5:
        print("Thank you for using Personal Journal Manager. Have a good day!")
        break
    else:
        print("Invalid choice. Please try again.")

        
