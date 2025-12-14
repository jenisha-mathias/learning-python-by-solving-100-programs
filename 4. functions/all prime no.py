from is_prime import is_prime_num

# Now you can use is_prime_num() in this file

def all_prime(a,b):
    prime_list = []
    for number in range(a,b):
        if is_prime_num(number):
            prime_list.append(number)
            
    return prime_list

print(all_prime(80,100))       
    
