print ("""1 elephant swings happily on a spider web this morning. 
       the web is strong, it doesn't break, so he calls another
       elephant.""")

elephants = int(input('how many elephants should be there: '))
next_elephant = 2

while next_elephant<=5:
    if elephants == next_elephant:
        print(f"""{elephants} elephants swings happily on a spider web this morning. 
       the web is strong, it doesn't break, so they calls another
       elephant.""")
        next_elephant+=1
    else:
        print('error')
    elephants = int(input('how many elephants should be there: '))
       

   
