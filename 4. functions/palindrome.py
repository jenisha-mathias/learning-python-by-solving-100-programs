def palindrome(word):
    count = 1
    new_word = ' '
    for element in range(len(word)):
        new_word+=word[len(word)-count]
        count+=1
    return new_word  

word = input('enter a word: ')

if word == palindrome(word):
    print('its a palindrome')
else:
    print('its not a palindrome')




    