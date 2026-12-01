"""
File: hangman.py
Name: Benjamin
-----------------------------
This program plays a console-based Hangman game.

The user is shown a word represented by dashes and tries to
guess the hidden word by entering one character in each round.
If the guessed character is correct, the program updates and
displays the word on the console.

The player has a limited number of chances, defined by
N_TURNS, to successfully guess the word and win the game.
"""


import random

# This constant controls the number of guess the player has.
N_TURNS = 7


def main():
    answer = random_word()
    dashed = '-' * len(answer)
    count = 7
    print('The word looks like: ' + dashed)
    print('You have 7 wrong guesses left.')
    input_ch = input('Your guess: ').upper()
    while True:
        if not input_ch.isalpha() or len(input_ch) != 1:
            print('Illegal format.')
            input_ch = input('')
        else:
            alpha = answer.find(input_ch)
            if alpha != -1:
                for i in range(len(answer)):
                    if answer[i] == input_ch:
                        dashed = dashed[:i] + input_ch + dashed[i+1:]
                if dashed == answer:
                    print('You are correct!')
                    print('You win!!')
                    print('The answer is: ' + answer)
                    break
                print('You are correct!')
                print('The word looks like: ' + dashed)
                print('You have ' + str(count) + ' wrong guesses left.')
                input_ch = input('Your guess: ').upper()
            else:
                print('There is no '+ str(input_ch) + '\'s in the word')
                count = count - 1
                if count == 0:
                    print('You are completely hung :(')
                    print('The answer is: ' + answer)
                    break
                print('The word looks like: ' + str(dashed))
                print('You have ' + str(count) + ' wrong guesses left.')
                input_ch = input('Your guess: ').upper()
            #這大概是我寫過最燒腦的作業，頭好痛！！！

def random_word():
    num = random.choice(range(9))
    if num == 0:
        return "NOTORIOUS"
    elif num == 1:
        return "GLAMOROUS"
    elif num == 2:
        return "CAUTIOUS"
    elif num == 3:
        return "DEMOCRACY"
    elif num == 4:
        return "BOYCOTT"
    elif num == 5:
        return "ENTHUSIASTIC"
    elif num == 6:
        return "HOSPITALITY"
    elif num == 7:
        return "BUNDLE"
    elif num == 8:
        return "REFUND"


# DO NOT EDIT CODE BELOW THIS LINE #

if __name__ == '__main__':
    main()
