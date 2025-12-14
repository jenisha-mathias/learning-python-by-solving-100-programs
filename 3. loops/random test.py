import random

numbers= [1,3,5,7,8]
score = 0

for digits in range(10):
    q1 = random.randint(1,100)
    q2 = random.choice(numbers)
    print(q1) 
    print(q2)
    total = q1 + q2

    answer = int(input('what is the sum of number: ')) 

    if total == answer:
        print('its correct')
        score+=1
    else:
        print('its wrong')

print("score is: ", score)
# for digits in range(10):
#     if total == question
#         print('its correct')
#         score+=1
#     else:
#         print('its wrong')
# print(score)