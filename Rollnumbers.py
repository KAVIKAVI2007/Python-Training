roll_numbers = [101, 105, 102, 108, 103]
search = int(input("Enter roll number to search: "))
if search in roll_numbers:
    position = roll_numbers.index(search)
    print("Roll number found at position:", position + 1)
else:
    print("Not found")
