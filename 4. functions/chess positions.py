
def odd_even(number, letter):
    if (
        (number == 1 or number == 3 or number == 5 or number == 7)
        and (letter == "a" or letter == "c" or letter == "e" or letter == "g")
    ) or (
        (number == 2 or number == 4 or number == 6 or number == 8)
        and (letter == "b" or letter == "d" or letter == "f" or letter == "h")
    ):
        print("black")
    else:
        print('white')
print(odd_even(2, "b"))      
    
    
    

      