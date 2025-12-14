number = int(input("enter the  number: "))
letter = input("enter the  letter: ")

odd = {1, 3, 5, 7}
even = {2, 4, 6, 8}
letter_odd = {"a", "c", "e", "g"}
letter_even = {"b", "d", "f", "h"}

# if (number in odd and letter in letter_odd ) or (number in even and letter in letter_even):
#     print("black")
# else:
#     print('white')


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
