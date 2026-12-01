"""
File: similarity.py (extension)
Name: Benjamin
----------------------------
This program is an extension of Assignment 3.

It compares a short DNA sequence, s2, with all possible
subsequences of a longer DNA sequence, s1. The approach
used in this program is similar to the techniques commonly
applied in the bioinformatics industry.
"""


def main():
    long_sequence = input('Please give me a DNA sequence to search: ').upper()
    short_sequence = input('What DNA sequence would you like to match? ').upper()
    print('The best match is ' + matching(long_sequence, short_sequence))

def matching(long_sequence, short_sequence):
    best_count = -1
    best_match = ''
    for i in range(len(long_sequence) - len(short_sequence) + 1):
        count = 0
        ans = ''
        for j in range(len(short_sequence)):
            dna = long_sequence[i + j]
            target = short_sequence[j]
            if dna == target:
                count += 1
                ans = ans + target
            else: ans = ans + dna
        if count > best_count:
            best_count = count
            best_match = ans
    return best_match
"""
sorry...this is the most difficult one I've ever written...
not hangman.py, I've been stuck multiple times...
it took me 2 and a half day to finish, unfortunately, I asked
claude for help in the end...
I apologize, sorry I couldn't make it by myself:(((
"""

# DO NOT EDIT CODE BELOW THIS LINE #

if __name__ == '__main__':
    main()
