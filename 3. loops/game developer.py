import random

num = random.randint(1,1000)
print(num)

for number in range(10):
    guess = int(input('enter guess num: '))
    
    if guess>num:
        print(f'the {guess} is too high')
    elif guess<num:
        print(f' the {guess} is too low')
    elif guess == num:
        print('viola')
        break