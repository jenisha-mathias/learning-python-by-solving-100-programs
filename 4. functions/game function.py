import random

num = random.randint(1,1000)
     
def guess_num(num):
    for number in range(10):
    
        if guess_num(num)>num:
            print(f'the {guess_num(num)} is too high')
        elif guess_num(num)<num:
            print(f' the {guess_num(num)} is too low')
        elif guess_num(num) == num:
            print('viola')
            break
    return num 
print(guess_num(5))

