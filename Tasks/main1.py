import time
import random
Number_of_Question=int(input('Enter The Number of Questions : '))
correct_answer=0
counter=0
start_time=time.time()
while counter<Number_of_Question:
    n1=random.randint(1,10)
    n2=random.randint(1,10)
    result=int(input(f'{counter+1}) What is {n1} + {n2} ? : '))
    if result==n1+n2:
        print('Correct Answer ')
        correct_answer+=1
    else :
        print(f'Worng ! {n1} + {n2} = {n1+n2} ')
    counter+=1
end_time=time.time()
print('-'*40)
print(f'Time is : {round(end_time-start_time)} Seconds')
print(f'Score : {correct_answer} / {Number_of_Question}')
    
        
        
        
    
    
    