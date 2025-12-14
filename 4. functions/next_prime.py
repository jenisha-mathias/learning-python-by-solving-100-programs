from is_prime import is_prime_num 

def next_prime(n):
    curr_num = n
    
    while True:
        curr_num+=1
        if is_prime_num(curr_num):
            break
        
    print(f"next prime numer for {n} is {curr_num}")
        
next_prime(7)

