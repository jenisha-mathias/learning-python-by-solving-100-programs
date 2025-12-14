def prime_num(num):
   is_prime = True
   for number in range(2, num):
       if num%number == 0: 
        is_prime = False
   return is_prime
print(prime_num(9))