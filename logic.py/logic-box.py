


def right_angled_triangle(rows):
    for i in range(1, rows + 1):
        print('*' * i)

def pyramid(rows):
    for i in range(1, rows + 1):
        print(' ' * (rows - i) + '*' * (2 * i - 1))

def left_angled_triangle(rows):
    for i in range(1, rows + 1):
        print(' ' * (rows - i) + '*' * i)

def analyze_range(start, end):
    total = 0
    for num in range(start, end + 1):
        if num % 2 == 0:
            print(f"Number {num} is Even")
        else:
            print(f"Number {num} is Odd")
        total += num
    print(f"Sum of all numbers from {start} to {end} is: {total}")

def main():
    while True:
        print("\nWelcome to the Pattern Generator and Number Analyzer!\n")
        print("Select an option:")
        print("1. Right-angled Triangle")
        print("2. Pyramid")
        print("3. Left-angled Triangle")
        print("4. Analyze a Range of Numbers")
        print("5. Exit")
       
        choice = int(input("Enter your choice: "))
       
        if choice == 1:
            rows = int(input("Enter the number of rows for the pattern: "))
            print("\nPattern:")
            right_angled_triangle(rows)
       
        elif choice == 2:
            rows = int(input("Enter the number of rows for the pattern: "))
            print("\nPattern:")
            pyramid(rows)
       
        elif choice == 3:
            rows = int(input("Enter the number of rows for the pattern: "))
            print("\nPattern:")
            left_angled_triangle(rows)

        elif choice == 4:
            start = int(input("Enter the start of the range: "))
            end = int(input("Enter the end of the range: "))
            analyze_range(start, end)

        elif choice == 5:
            print("Exiting the program. Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()




