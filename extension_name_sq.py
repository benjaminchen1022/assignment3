"""
File: name_sq.py (extension)
Name: Benjamin
----------------------------
This program is an extension of Assignment 3.

It asks the user to enter a name and then prints a
square pattern based on the given name to the console.
"""


def main() :
    print('This program prints a name in a square pattern!')
    name = input('Name: ')
    is_square(name)

def is_square(name):
    space = ' ' * (len(name) - 2)
    reverse = backward(name)
    print(name)
    for i in range(1, len(name)-1):
        print(name[i] + space + reverse[i])
    print(reverse)

def backward(name):
    ans = ''
    for i in range(len(name)-1, -1, -1):
        ch = name[i]
        ans = ans + ch
    return ans

# DO NOT EDIT CODE BELOW THIS LINE #

if __name__ == '__main__':
    main()
