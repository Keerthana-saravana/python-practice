
s = input("Enter a string: ")

while True:
    print("\n----- STRING OPERATIONS -----")
    print("1. Length")
    print("2. Uppercase")
    print("3. Lowercase")
    print("4. Reverse")
    print("5. Palindrome")
    print("6. Count vowels")
    print("7. Exit")

    try:
        ch = int(input("Enter your choice: "))
    except ValueError:
        print("Please enter a valid number!")
        continue

    if ch == 1:
        print("Length:", len(s))

    elif ch == 2:
        print("Uppercase:", s.upper())

    elif ch == 3:
        print("Lowercase:", s.lower())

    elif ch == 4:
        print("Reverse:", s[::-1])

    elif ch == 5:
        if s == s[::-1]:
            print("Palindrome")
        else:
            print("Not Palindrome")

    elif ch == 6:
        count = 0

        for i in s:
            if i.lower() in "aeiou":
                count += 1

        print("Number of vowels:", count)

    elif ch == 7:
        print("Exiting the program...")
        break

    else:
        print("Invalid choice! Please select 1 to 7.")
