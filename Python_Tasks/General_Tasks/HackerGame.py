import random
import time
def GetPassword(length):
    digits=[str(i) for i in range(9)]
    lower_letters=[chr(i) for i in range(ord('a'),ord('z')+1)]
    upper_letters=[chr(i) for i in range(ord('A'),ord('Z')+1)]
    all_characters=digits+lower_letters+upper_letters
    while True:
        PasswordFormat=''
        has_digit=False
        has_lower_letter=False
        has_upper_letter=False
        for i in range(length):
            char=random.choice(all_characters)
            PasswordFormat+=char
        for i in PasswordFormat:
            if i in digits:
                has_digit=True
            if i in lower_letters:
                has_lower_letter=True
            if i in upper_letters:
                has_upper_letter=True
        if has_digit and has_lower_letter and has_upper_letter:
            print(PasswordFormat)
            if PasswordFormat=="Mh7":
                print('Success To Get Password !')
                break
        else:
            continue       
while True:
    try:
        length=int(input('Enter The Length of Password Digits : '))
        break
    except:
        print('Please Try Again To Add a Number of Length ')
        continue
start_time=time.time()
GetPassword(length)
end_time=time.time()
print(f'Time Spend To Get Password : {time.strftime("%H:%M:%S",time.gmtime(end_time-start_time))}')