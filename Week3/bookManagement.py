# show available commands at the beginning
print(f"""
{'=' * 30}
{'AVAILABLE COMMANDS'}
{'=' * 30}
1. ADD title, author
2. REMOVE title
3. SEARCH title
4. EXIT
{'=' * 30}
""")

# List to store books
books = []

# Main loop to handle user commands, keep running until the user decides to exit
while True:
    command = input("Enter a command: ").strip()
    if command.upper() == "EXIT":
        break

    # Split into two parts at the first space
    parts = command.split(" ", 1)

    if len(parts) < 2:
        print("Invalid input. Please use ADD, REMOVE, or SEARCH followed by the book title and author.")
        continue

    action = parts[0].upper()
    details = parts[1].strip()

    if action == "ADD":
        if "," not in details:
            print("Invalid input. Please use ADD, REMOVE, or SEARCH followed by the book title and author.")
            continue

        # Split at the last comma so commas inside the title are preserved
        book_info = details.rsplit(",", 1) 
        title = book_info[0].strip()
        author = book_info[1].strip()

        if not title or not author:
            print("Invalid input. Please enter both a book title and author.")
            continue

        # Check if book already exists
        already_exists = False
        for book in books:
            if book["title"].lower() == title.lower():
                already_exists = True
                break

        if already_exists:
            print("This book is already in your collection.")
        else:
            new_book = {"title": title, "author": author}
            books.append(new_book)
            print(f"Added: {title} by {author}")

    elif action == "REMOVE":
        removed = False
        for book in books:
            if book["title"].lower() == details.lower():
                books.remove(book)
                print(f"Removed: {book['title']}")
                removed = True
                break

        if not removed:
            print("Book not found.")

    elif action == "SEARCH":
        found = False
        for book in books:
            if book["title"].lower() == details.lower():
                print(f"Book found: {book['title']} by {book['author']}")
                found = True
                break

        if not found:
            print("Book not found.")

    else:
        print("Invalid input. Please use ADD, REMOVE, SEARCH or EXIT.")