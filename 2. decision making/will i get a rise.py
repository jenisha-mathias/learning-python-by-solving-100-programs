print('the raise based on performance')

salary = 2000
performance = float(input('enter the performance: '))


if performance == 0.5:
    result = salary * performance
    print(f'there is a {result} rise and its exceptional performance')

elif performance== 0.25:
    result = salary * performance
    print(f'there is rise of {result} and its good performance')

else:
    print(f'there is no rise and the salary remains {salary}')