mins = 100 
mssg = 100
data = 6
total = 10+6+0.36

total_mins = int(input('total talktime: '))
total_mssg = int(input('total messages: '))
total_data = int(input('total data consumbed: '))

if total_mins > 100:
    min_long = total_mins - 100
    cost = min_long * 0.2
    print(f'the total cost of talktime is {cost + total} pounds')


elif total_mssg > 100:
    mssg_more = total_mssg - 100
    mssg_cost = mssg_more * 0.8
    print(f'the messages were total of {mssg_cost + total} pounds')


elif total_data > 6:
    data_more = total_data - 6
    data_cost = data_more * 5
    print(f'the total data cost is {data_cost + total} pounds ')

else:
    print(f'the total cost was {total} pounds and there is no extra charge')