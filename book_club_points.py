# CSU Global Bookstore Book Club - Reward Points Calculator

def main():
    # Input: number of books purchased this month
    books = int(input("Enter the number of books purchased this month: "))

    # Calculations: award points based on the scale
    if books >= 8:
        points = 60
    elif books >= 6:
        points = 30
    elif books >= 4:
        points = 15
    elif books >= 2:
        points = 5
    else:
        points = 0

    # Output: total points awarded
    print(f"You earned {points} points this month.")


main()
