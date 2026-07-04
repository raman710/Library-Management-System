import os

FILE_NAME = "library.txt"

# Create file if it doesn't exist
if not os.path.exists(FILE_NAME):
    open(FILE_NAME, "w").close()


# Add Book
def add_book():
    book_id = input("Enter Book ID: ")
    title = input("Enter Book Title: ")
    author = input("Enter Author Name: ")

    with open(FILE_NAME, "a") as file:
        file.write(book_id + "," + title + "," + author + ",Available\n")

    print("Book Added Successfully!\n")


# View Books
def view_books():
    with open(FILE_NAME, "r") as file:
        data = file.readlines()

    if not data:
        print("No Books Available!\n")
        return

    print("\n------ Library Books ------")
    print("ID\tTitle\t\tAuthor\t\tStatus")
    print("-" * 50)

    for line in data:
        book = line.strip().split(",")
        print(f"{book[0]}\t{book[1]}\t\t{book[2]}\t\t{book[3]}")
    print()


# Search Book
def search_book():
    search = input("Enter Book ID or Title: ").lower()

    found = False

    with open(FILE_NAME, "r") as file:
        for line in file:
            book = line.strip().split(",")

            if search == book[0].lower() or search == book[1].lower():
                print("\nBook Found")
                print("ID:", book[0])
                print("Title:", book[1])
                print("Author:", book[2])
                print("Status:", book[3])
                found = True

    if not found:
        print("Book Not Found!\n")


# Issue Book
def issue_book():
    book_id = input("Enter Book ID to Issue: ")

    with open(FILE_NAME, "r") as file:
        books = file.readlines()

    updated = []
    found = False

    for line in books:
        book = line.strip().split(",")

        if book[0] == book_id:
            found = True
            if book[3] == "Available":
                book[3] = "Issued"
                print("Book Issued Successfully!")
            else:
                print("Book Already Issued!")

        updated.append(",".join(book) + "\n")

    if found:
        with open(FILE_NAME, "w") as file:
            file.writelines(updated)
    else:
        print("Book ID Not Found!")


# Return Book
def return_book():
    book_id = input("Enter Book ID to Return: ")

    with open(FILE_NAME, "r") as file:
        books = file.readlines()

    updated = []
    found = False

    for line in books:
        book = line.strip().split(",")

        if book[0] == book_id:
            found = True
            if book[3] == "Issued":
                book[3] = "Available"
                print("Book Returned Successfully!")
            else:
                print("Book is Already Available!")

        updated.append(",".join(book) + "\n")

    if found:
        with open(FILE_NAME, "w") as file:
            file.writelines(updated)
    else:
        print("Book ID Not Found!")


# Delete Book
def delete_book():
    book_id = input("Enter Book ID to Delete: ")

    with open(FILE_NAME, "r") as file:
        books = file.readlines()

    updated = []
    found = False

    for line in books:
        book = line.strip().split(",")

        if book[0] == book_id:
            found = True
            continue

        updated.append(line)

    if found:
        with open(FILE_NAME, "w") as file:
            file.writelines(updated)
        print("Book Deleted Successfully!")
    else:
        print("Book ID Not Found!")


# Main Menu
while True:
    print("\n========== Library Management System ==========")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Issue Book")
    print("5. Return Book")
    print("6. Delete Book")
    print("7. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        add_book()

    elif choice == "2":
        view_books()

    elif choice == "3":
        search_book()

    elif choice == "4":
        issue_book()

    elif choice == "5":
        return_book()

    elif choice == "6":
        delete_book()

    elif choice == "7":
        print("Thank You for Using Library Management System!")
        break

    else:
        print("Invalid Choice! Please Try Again.")