length = int(input('enter your shelf length in cm:'))
product = int(input('enter your product size in cm:'))
products_that_fits = length // product
print(f'for the shelf with {length} cm length can fit {products_that_fits} product of size {product} cm')
