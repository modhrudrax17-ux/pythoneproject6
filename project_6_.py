# ==========================================
# PERSONAL JOURNAL MANAGER
# File Handling + OOP + Exception Handling
# ==========================================
from datetime import datetime

class JournalManager:

    def __init__(self, filename="journal.txt"):
        self.filename = filename

    # Add Entry
    def add_entry(self):
        try:
            entry = input("\nEnter your journal entry:\n")
            date_time=datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            with open(self.filename, "a") as file:
                file.write(date_time+"\n")
                file.write(entry + "\n\n") # overwrite in place of self.filename=journal.txt
            
            print("\nEntry added successfully!")

        except Exception as e:
            print("Error:", e)

    # View Entries
    def view_entries(self):
        try:

            
            with open(self.filename, "r") as file:
                
    
                #any name=previos onj.read()
                data = file.read() # view whole file

                if data.strip() == "": # it check condition epmty or not 
                    print("\nNo journal entries found!")

                else:
                    
                    print("\nJournal Entries: ")
                    print("-" * 40) # it make seperated line
                    print(data)

        except FileNotFoundError:
            print("\nError!: Journal file does not exist!. Please add an entry first.")

    # Search Entry
    def search_entry(self):
        try:
            search_text = input("\nEnter keyword, date, or time to search: ")
            found = False

            with open(self.filename, "r") as file:
                lines = file.readlines()

            # Assuming each record is:
            # Date & Time
            # Entry
            # --------------------------------

            for i in range(0, len(lines), 3):

                if i + 1 >= len(lines):
                    break

                datetime_line = lines[i].strip()
                entry_line = lines[i + 1].strip()

                if (search_text.lower() in datetime_line.lower() or
                    search_text.lower() in entry_line.lower()):

                    found = True

                    print("\n" + datetime_line)
                    print(entry_line)
                    print("-" * 40)

            if not found:
                print(f"\nNo entries found for: {search_text}")

        except FileNotFoundError:
            print("\nJournal file does not exist!")

    # Delete All Entries
    def delete_all_entries(self):
        try:
            with open(self.filename, "r") as file:
                #any name=previos onj.read()
                data = file.read() # view whole file

                if data.strip() != "": # it check condition epmty or not

                    print("\nAre you sure you want to delete all entries?: ")
                    print("1. yes")
                    print("2. no")
                    confirm = input("Enter option: ")

                    if confirm == "1":
                        with open(self.filename, "w") as file:
                            pass

                        print("All journal entries have been deleted.")
                    elif confirm == "2":
                        print("\nDeletion cancelled.")

                    else:
                        print("Invalid!")

                else:
                    print("\nNo journal entries Available!")

        except Exception as e:
            print("Error:", e)


#make object
journal = JournalManager()

print("\n===================================")
print(" Welcome to Personal Journal Manager!")
print("===================================")

while True:

    print("\n1. Add New Entry")
    print("2. View All Entries")
    print("3. Search For An Entry")
    print("4. Delete All Entries")
    print("5. Exit")

    choice = input("\nPlease select an option: ")

    if choice == "1":
        journal.add_entry()

    elif choice == "2":
        journal.view_entries()

    elif choice == "3":
        journal.search_entry()

    elif choice == "4":
        journal.delete_all_entries()

    elif choice == "5":
        print("\nThank you for using Personal Journal Manager!")
        break

    else:
        print("\nInvalid! option. Please select a valid option")