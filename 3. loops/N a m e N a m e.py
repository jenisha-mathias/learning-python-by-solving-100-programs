# name = 'jenisha'
# reps = int(input('enter the reps: '))
def name_rep(name, reps):
    for element in range(reps):
        for letters in name:
            print(letters, end=' ')
print(name_rep("jenisha", 5))     