# total = 10
# repition = 0
  
# while repition < 10:
#     add = int(input('enter thr addition number: '))
#     choice = input('should we add: ')
#     if choice == 'yes':
#        total+=add
#        print(total)
#     repition += 1

#for loop
# total = 12
# repition = 3
def sum():
  total = 0
  repition = 0
  while repition<5:
    add = int(input('enter the number: ')) 
    choice = input('should add yes/no: ').lower() 
    if choice == 'yes':
      total+=add
      print(total)
      repition+=1
  print(f'the total is {total}')
    
sum()    
    