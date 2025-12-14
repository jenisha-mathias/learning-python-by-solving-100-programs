def bin_to_deci(number):
    decimal=0
    count = 1
    for digit in number:
        decimal +=int(digit)*2**(len(number)-count)
        count+=1
    return decimal
print(bin_to_deci("110"))        
        
    