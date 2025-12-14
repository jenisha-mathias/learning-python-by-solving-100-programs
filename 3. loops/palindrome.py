# word = input('enter a word: ')
# count = 1
# for letter in word:
#      new_word = len(word) - count
#      print(letter)
#      if letter == word:
#          print('paldrm')
     
         
# word = input('enter a word: ')
# ulta_word = ""
# for pos in range(0,len(word)):
#     # print("---")
#     # print(pos, word[pos])
#     ulta_pos = len(word) - 1 - pos
#     # print(ulta_pos,  word[ulta_pos] )
#     ulta_word += word[ulta_pos]

# if word == ulta_word:
#     print(">>>   yakomama")
# else:
#     print(">>>   tikanova")

# word = input('entr a word: ')
# rev_word = ""

# for idx in range(len(word)):
#     rev_word += word[len(word)-1-idx]
    
# print("rev word: ",rev_word)
    
# if word == rev_word:
#     print('palindrm')
# else:
#     print('no')

print(3/2)
word = input('entr a word: ')
idx = 0
isPalindrome = True
while idx < (len(word) / 2):
    rev_idx = len(word) - 1 -idx
    rev_letter = word[rev_idx]
    letter = word[idx]
    
    # print(rev_idx, idx)
    
    if letter != rev_letter:
        isPalindrome = False
        break
    
    idx += 1

print("isPalindrome:", isPalindrome)