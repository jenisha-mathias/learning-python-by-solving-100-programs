def is_prime_num(num):
    is_primenumber = True
    for dividend in range(2, int(num**0.5) + 1):
        if num%dividend == 0:
            is_primenumber = False
    return is_primenumber 