number = 2365
last_number = number % 10
middle_number = (number//10%10)
second_number = (number//100%10)
first_number = number//1000
sum_of_numbers= first_number + second_number + middle_number + last_number
print(f'{number} : {first_number} + {second_number} + {middle_number} + {last_number} = {sum_of_numbers}')