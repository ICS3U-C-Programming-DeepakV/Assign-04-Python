#!/usr/bin/env python3
# Created By: Deepak
# Date: 11/29/2026
# This program calculates the Greatest Common Factor (GCF) of two numbers.


def main():
    # Gets two numbers from the user
    num1 = int(input("Enter the first number: "))
    num2 = int(input("Enter the second number: "))

    # Starts checking from the smaller number
    counter = min(num1, num2)

    # Finds the greatest common factor
    while counter > 0:
        if num1 % counter == 0 and num2 % counter == 0:
            print(f"The GCF is {counter}")
            break
        else:
            counter = counter - 1


if __name__ == "__main__":
    main()
