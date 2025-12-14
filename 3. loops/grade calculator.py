# science_score = int(input('what is science score: '))
# maths_score = int(input('what is the maths score: '))
# english_score = int(input('what is the english score: '))
# score = [science_score, maths_score, english_score]
# total_score = sum(score)
# average_score = total_score/len(score)
# highest_score = max(score)
# lowest_score = min(score)

# print(f'average_score is{average_score :.2f}')
# print(highest_score)
# print(lowest_score)
scores = []
while True:
    inp = (input('what is the score: '))
    if inp == "done":
        break
    score = int(inp) 
    scores.append(score)
if scores:
    
    highest_score = max(scores)
    total_score = sum(scores)
    average = total_score/len(scores)
    lowest_score = min(scores)
    
    
     
    if average >= 90:
            print('you have A grade')
    elif 80<= average<90:
            print('your grade is B')
    elif 70<= average < 80:
            print('your grade is C')  
    elif 60<= average < 70:
            print('your grade is D')  
    else:
            print('your grade is F')    
    
    print(f'the average score is: {average :.2f}')
    print(f'the highest score is: {highest_score}')
    print(f'the lowest score is: {lowest_score}')
    
else:
    print("none entered")

