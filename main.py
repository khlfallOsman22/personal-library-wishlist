# Create two lists to store owned books and desired books
owned_books = []
wishlist = []

# Ask the user to enter the first book they own
book_name = input("Enter name of a book you have: ")
owned_books.append(book_name)

# Allow the user to add another book or skip
book_name = input("Enter name of another book you have (or press Enter to skip): ")

if book_name:
    owned_books.append(book_name)

# Display the current personal library
print(f"Your library is: {owned_books}")


# Ask the user to enter the first book they wish to have
book_name = input("Enter name of a book you wish to have: ")
wishlist.append(book_name)

# Allow the user to add another desired book or skip
book_name = input("Enter name of another book you wish to have (or press Enter to skip): ")

if book_name:
    wishlist.append(book_name)

# Display the current wishlist
print(f"Your wishlist is: {wishlist}")


# Ask whether the user has obtained a book from the wishlist
obtained_book = input("Enter the name of a book from your wishlist that you've obtained (or press Enter to skip): ")

if obtained_book:

    # Check whether the book exists in the wishlist
    if obtained_book in wishlist:

        # Move the book from the wishlist to the personal library
        owned_books.append(obtained_book)
        wishlist.remove(obtained_book)

        # Display the updated lists
        print(f"Updated library: {owned_books}")
        print(f"Updated wishlist: {wishlist}")

    else:
        # Display a message if the book is not in the wishlist
        print("Invalid choice")
        print(f"Your library is: {owned_books}")
        print(f"Your wishlist is: {wishlist}")

else:
    # Display the lists without making any changes
    print(f"Your library is: {owned_books}")
    print(f"Your wishlist is: {wishlist}")


# Ask whether the user wants to donate a book from their library
donated_book = input("Enter the name of a book from your library to donate (or press Enter to skip): ")

if donated_book:

    # Check whether the book exists in the personal library
    if donated_book in owned_books:

        # Remove the donated book from the personal library
        owned_books.remove(donated_book)

        # Display the updated library
        print(f"Updated library: {owned_books}")

    else:
        # Display a message if the book is not in the library
        print("Invalid choice")
        print(f"Your library is: {owned_books}")

else:
    # Display the library without making any changes
    print(f"Your library is: {owned_books}")
  
