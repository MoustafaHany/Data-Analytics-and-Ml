import random
import time
import math
def QuestionGame(NumberOfQuestions,RateOfLevel):
    CorrectAnswer=0
    WorngAnswer=0
    Counter=0
    startTime=time.time()
    while Counter<NumberOfQuestions:
        if RateOfLevel==1:
            num1=random.choice([i for i in range(200)])
            num2=random.choice([i for i in range(200)])
            ops=random.choice(['+','-'])
            while True:
                try:
                    result=int(input(f'{Counter+1}) What is {num1} {ops} {num2} ? : '))
                    if (ops=='+') and (result==num1+num2) or (ops=='-') and (result==num1-num2):
                        print('Your Answer is Correct 🎉🥳')
                        print('-'*35)
                        CorrectAnswer+=1
                        break
                    else:
                        print('Worng Answer 😕 ')
                        CorrectResult=num1+num2 if ops=='+' else num1-num2
                        print(f'Answer of {num1} {ops} {num2} is {CorrectResult}')
                        print('-'*35)
                        WorngAnswer+=1
                        break
                except:
                    print('Please Enter a Number')
                    continue
        elif RateOfLevel==2:
            num1=random.choice([i for i in range(200,400)])
            num2=random.choice([i for i in range(200,400)])
            ops=random.choice(['+','-'])
            while True:
                try:
                    result=int(input(f'{Counter+1}) What is {num1} {ops} {num2} ? : '))
                    if (ops=='+') and (result==num1+num2) or (ops=='-') and (result==num1-num2):
                        print('Your Answer is Correct 🎉🥳')
                        print('-'*35)
                        CorrectAnswer+=1
                        break
                    else:
                        print('Worng Answer 😕 ')
                        CorrectResult=num1+num2 if ops=='+' else num1-num2
                        print(f'Answer of {num1} {ops} {num2} is {CorrectResult}')
                        print('-'*35)
                        WorngAnswer+=1
                        break
                except:
                    print('Please Enter a Number')
                    continue
        elif RateOfLevel==3:
            num1=random.choice([i for i in range(400,600)])
            num2=random.choice([i for i in range(400,600)])
            ops=random.choice(['+','-'])
            while True:
                try:
                    result=int(input(f'{Counter+1}) What is {num1} {ops} {num2} ? : '))
                    if (ops=='+') and (result==num1+num2) or (ops=='-') and (result==num1-num2):
                        print('Your Answer is Correct 🎉🥳')
                        print('-'*35)
                        CorrectAnswer+=1
                        break
                    else:
                        print('Worng Answer 😕 ')
                        CorrectResult=num1+num2 if ops=='+' else num1-num2
                        print(f'Answer of {num1} {ops} {num2} is {CorrectResult}')
                        print('-'*35)
                        WorngAnswer+=1
                        break
                except:
                    print('Please Enter a Number')
                    continue
        elif RateOfLevel==4:
            num1=random.choice([i for i in range(600,800)])
            num2=random.choice([i for i in range(600,800)])
            ops=random.choice(['+','-'])
            while True:
                try:
                    result=int(input(f'{Counter+1}) What is {num1} {ops} {num2} ? : '))
                    if (ops=='+') and (result==num1+num2) or (ops=='-') and (result==num1-num2):
                        print('Your Answer is Correct 🎉🥳')
                        print('-'*35)
                        CorrectAnswer+=1
                        break
                    else:
                        print('Worng Answer 😕 ')
                        CorrectResult=num1+num2 if ops=='+' else num1-num2
                        print(f'Answer of {num1} {ops} {num2} is {CorrectResult}')
                        print('-'*35)
                        WorngAnswer+=1
                        break
                except:
                    print('Please Enter a Number')
                    continue
        elif RateOfLevel==5:
            num1=random.choice([i for i in range(800,1000)])
            num2=random.choice([i for i in range(800,1000)])
            ops=random.choice(['+','-'])
            while True:
                try:
                    result=int(input(f'{Counter+1}) What is {num1} {ops} {num2} ? : '))
                    if (ops=='+') and (result==num1+num2) or (ops=='-') and (result==num1-num2):
                        print('Your Answer is Correct 👏')
                        print('-'*35)
                        CorrectAnswer+=1
                        break
                    else:
                        print('Worng Answer 😕 ')
                        CorrectResult=num1+num2 if ops=='+' else num1-num2
                        print(f'Answer of {num1} {ops} {num2} is {CorrectResult}')
                        print('-'*35)
                        WorngAnswer+=1
                        break
                except:
                    print('Please Enter a Number')
                    continue
        Counter+=1
    endTime=time.time()
    print(f'🏆 Score {CorrectAnswer} / {NumberOfQuestions}')
    if CorrectAnswer>=NumberOfQuestions/2:
        print('🎉 Congratulations! 🌟 You achieved a great score! 👏 ')
    print(f'⏳ Time Spend is : {time.strftime("%H:%M:%S" , time.gmtime(endTime-startTime))}')
def print_List():
    LevelList=[1,2,3,4,5]
    ExplainList=['Very Easy','Easy','Medium','Hard','Very Hard']
    for i in range(len(LevelList)):
        print(f'{LevelList[i]} : {ExplainList[i]}')
while True:
    try:
        NumberOfQuestions=int(input('Enter The Number of Questions : '))
        break
    except:
        print('Please Enter Only Number !')
        continue
while True:
    print_List()
    try:
        RateOfLevel=int(input('Please Enter The Rate of Level Questions (1:5) : '))
        if RateOfLevel in [1,2,3,4,5]:
            break
        else :
            continue
    except:
        print('Please Enter Only Number !')
        continue 
print('-'*35)
print(f'     Questions of Level {RateOfLevel}      ')
print('-'*35)
QuestionGame(NumberOfQuestions,RateOfLevel)
