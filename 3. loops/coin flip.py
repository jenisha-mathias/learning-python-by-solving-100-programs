# coin_flip = 0
# total_flip = [ 'H' if coin_flip == 1 else 'T']
# coin_flip = 1
# total_flip.append('H' if coin_flip == 1 else 'T')
# print(total_flip)

import random

for i in range(5):
    print(f'trial {i}')
    coin_flip = ['H', 'T']
    all_flips = []

    while True:
        if len(all_flips) >= 4:
            last_4_flips = all_flips[-4:]
            are_all_H = all(flip == 'H' for flip in last_4_flips)
            are_all_T = all(flip == 'T' for flip in last_4_flips)
            if are_all_H or are_all_T:
                print(f"{all_flips} ({len(all_flips)} flips")
                break
        
        new_flip = random.choice(coin_flip)

        all_flips.append(new_flip)
        
        
    
        
   