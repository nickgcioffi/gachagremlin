import random

currency = 16000

pulls = currency // 160

ten_pulls = currency // 1600

# print(f'You have {currency} ready for pulls')

# print(f'You can do {pulls} single pulls or {ten_pulls} ten pulls.')

# Prompt for pull (Y or N)
# If Y, then 

answer = input('Would you like to do a TEN pull, a single pull, or nothing? ')

# Make sure they are broke here.

if answer == 'ten pull':
    pull_history = []
    currency = currency - 1600
    for i in range(10):
        pull = random.randint(1, 10)
        if pull == 1:
            print('you win')
            pull_history.append(pull)
        else:
            pull_history.append(pull)

        
    print(pull_history)

    
    # elif answer == 'single pull':
    #     currency = currency - 1600
    #         for i in range(10):

    # else:
    #     return False




