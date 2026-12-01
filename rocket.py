"""
File: rocket.py
Name: Benjamin
-----------------------
This program implements a console-based application that
draws an ASCII art rocket.

The size of the rocket is determined by a constant named
SIZE, which is defined at the top of the file. The output
format should match the sample run shown in the Assignment 3 handout.
"""

# This constant determines rocket size.
SIZE = 3

def head():
    for i in range(SIZE):
        for j in range(SIZE-i):
            print(" ", end="")
        for j in range(i+1):
            print("/", end="")
        for j in range(i+1):
            print("\\", end="")
        print("")

def belt():
    for i in range(1):
        for j in range(SIZE*2+2):
            if j == 0:
                print("+", end="")
            elif j == SIZE*2+1:
                print("+", end="")
            else:
                print("=", end="")
        print("")

def upper():
    for i in range(SIZE):
        for j in range(SIZE):
            if j == 0:
                print("|", end="")
        for j in range(SIZE-i-1):
            print(".", end="")
        for j in range(i+1):
            print("/\\", end="")
        for j in range(SIZE-i-1):
            print(".", end="")
        for j in range(SIZE*2+2):
            if j == SIZE*2+1:
                print("|", end="")
        print("")

def lower():
    for i in range(SIZE):
        for j in range(SIZE):
            if j == 0:
                print("|", end="")
        for j in range(i):
            print(".", end="")
        for j in range(SIZE-i):
            print("\\/", end="")
        for j in range(i):
            print(".", end="")
        for j in range(SIZE * 2 + 2):
            if j == SIZE * 2 + 1:
                print("|", end="")
        print('')




def main():
    head()
    belt()
    upper()
    lower()
    belt()
    head()


# DO NOT EDIT CODE BELOW THIS LINE #

if __name__ == "__main__":
    main()
