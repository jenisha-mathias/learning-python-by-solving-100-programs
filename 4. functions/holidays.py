def christmas():
    print('its a chirstmas')
    
def new_year():
    print('its new year')
    
def halloween():
    print('its halloween')

def error():
    print('its not a holiday')
  
def check(day, month):
    if day == 25 and month == 12:
       print(christmas()) 
    elif day == 1 and month == 1:
        print(new_year())
    elif day == 31 and month == 10:
        print(halloween())
    else:
        print(error())
    
check(25,12)    
    
