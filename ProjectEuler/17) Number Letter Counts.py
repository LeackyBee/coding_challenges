THOUSAND = 8
HUNDRED = 7
AND = 3
DIGITS_AND_TEENS = [0,3,3,5,4,4,3,5,5,4,3,6,6,8,8,7,7,9,8,8]
TENS = [0,0,6,6,5,5,5,7,6,6]

"""
nine hundred and ninety nine
nine hundred and eighty
Idea here is to break a number down and then map each part to the length, e.g. we have:
- 342 -> 3x100 + and + 40 + 2 -> three hundred and forty two -> 5 + 7 + 3 + 5 + 3 -> 23
- 935 -> 9x100 + and + 30 + 5 -> nine hundred and thirty five -> 4 + 7 + 3 + 6 + 4 -> 24
- 885 -> eight hundred and eighty five -> 5 + 7 + 3 + 6 + 4 -> 25
- 890 - eight hundred and ninety -> 5 + 7 + 3 + 6 -> 21
Caveats:
AND is only added if there is a nonzero tens/digit place
"""

def num_to_length(num):
    """
    Split num into an array (935 -> [9,3,5])
    Iterate right to left
    """
    add_and = False
    digits = list(str(num))
    digits.reverse()
    sum = 0
    if len(digits)==1: ## single digit
        print("single")
        return DIGITS_AND_TEENS[int(digits[0])]
    if int(digits[1]) == 1: ## teens
        print("teens")
        sum += DIGITS_AND_TEENS[int(digits[0])+10]
    else: ## non-single digit, and not teens
        print("other")
        sum += DIGITS_AND_TEENS[int(digits[0])]

    ## add in tens place
    if int(digits[1]) > 1:
        sum += TENS[int(digits[1])]

    if len(digits)>2:
        if sum:
            add_and = True
        if int(digits[2]):
            sum += DIGITS_AND_TEENS[int(digits[2])] + HUNDRED
        if add_and:
            sum += AND
    if len(digits)>3:
        sum += DIGITS_AND_TEENS[int(digits[3])] + THOUSAND

    return sum

def solver(lim):
    sum = 0
    for i in range(1,lim+1):
        length = num_to_length(i)
        print(i,length)
        sum += length
    print(f"Total is ", sum)

solver(1000)






