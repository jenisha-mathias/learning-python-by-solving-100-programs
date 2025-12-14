from chronometer import Chronometer  # note capital C

with Chronometer() as chrono:
   for celsius in range(0,101,5):
    fah = celsius * 9/5 + 32
    print(f'{celsius} degree celsius is {fah} degree fahrenheit')

print(chrono)