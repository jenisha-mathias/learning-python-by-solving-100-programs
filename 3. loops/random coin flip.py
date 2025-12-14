# import random
# coin_flip = ['head', 'tail']
# print(random.choice(coin_flip))
   # or,

import random
flip = random.randint(0,1)
if flip == 0:
    face = 'head'
else:
    face = 'tail'
print(face)
    
guess = input('enter the flip: ')
if guess == face:
    print('youre right')
else:
    print('youre wrong')