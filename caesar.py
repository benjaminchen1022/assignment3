"""
File: caesar.py
Name: Benjamin
------------------------------
This program demonstrates the idea of the Caesar cipher.

The user is first asked to enter a number that determines
how much the alphabet should be shifted to form a cipher
table. After that, any input string will be encrypted
using the generated cipher.
"""


# This constant shows the original order of alphabetic sequence.
ALPHABET = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'


def main():
    key = int(input('key: '))
    # 4
    data = input('What is the ciphered string: ').upper()
    new_alpha = shift_alpha(key)
    print("The deciphered string is: " + secret_word(data, new_alpha))
    #WXYZABCDEFGHIJKLMNOPQRSTUV

def shift_alpha(key):
    ans = ""
    ans += ALPHABET[26-key:]
    ans += ALPHABET[:26-key]
    return ans

def secret_word(data, new_alpha):
    ans = ''
    for i in range(len(data)):
        ch = data[i]
        if ch == " ":
            ans = ans + ch
        else:
            index = new_alpha.find(ch)
            if index == -1:
                ans = ans + ch
            else:
                new_ch = ALPHABET[index]
                ans = ans + new_ch
    return ans








# DO NOT EDIT CODE BELOW THIS LINE #

if __name__ == '__main__':
    main()
