def pos_nega_0(number):
    if number >= -10 and number <= 10:
        if number >= 1 and number <= 10:
            print(f'{number} is positive')
        elif number >= -10 and number < 0:
            print(f'{number} is negative')
        elif number == 0:
            print(f'{number} is zero')
        else:
            print('error')
pos_nega_0(-2) 
pos_nega_0(8) 
pos_nega_0(-4)           
            