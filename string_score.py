"""
File: string_score.py
Name: Benjamin
------------------------------
This program calculates a score for a given string based on
the types of characters it contains.

Digits are worth 1 point, uppercase letters are worth 2 points,
and lowercase letters are worth 3 points. The score() function
iterates through each character in the string, adds up the
corresponding points, and prints the final total score.
"""


def main():
    print(score('1aB4rC'))    # digit->1 ; upper->2; lower->3
    # 12
    print(score('aaaaA3'))
    # 15


def score(string):
    point = 0
    for i in range(len(string)):
        if string[i].isdigit():
            point += 1
        elif string[i].isupper():
            point += 2
        else:
            point += 3
    return point

if __name__ == '__main__':
    main()