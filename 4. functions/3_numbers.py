# def random_num(a,b,c):
#     average_num = (a+b+c)/3
#     return average_num                   
# print(random_num(6,6.5,7))   
import random
def random_num(a,b,c):
    print(f'the average is {(a+b+c)/3}') 
    
num1 = random.randint(1,10)
num2 = random.randint(1,20)
num3 = random.randint(20,30)
print(f'the random numbers are {num1},{num2},{num3}')
random_num(num1,num2,num3 )

