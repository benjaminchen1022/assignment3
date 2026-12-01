
def main():
    s = '123JeRrY'
    ans = my_lower(s)
    print(ans)

def my_lower(s):
    ans = ""
    for i in range(len(s)):
        ch = s[i]
        if ch.isupper():
            ans = ans + ch.islower()
        else:
            ans = ans + ch
    return ans





# DO NOT EDIT CODE BELOW THIS LINE #

if __name__ == '__main__':
    main()