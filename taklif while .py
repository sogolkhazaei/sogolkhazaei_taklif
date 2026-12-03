#-----------------------------17-----------------------------


i=0
while i<11:
    print(i)
    i=i+1
    
    
#----------------------------18---------------------------




i=0
start=int(input('please enter start number:'))
stop=int(input('please enter stop number:'))
step=int(input('please enter your steps:'))
while i<stop:
    i=i+step
    print(i)
    
    

    
#--------------------------19---------------------------
    
i=1
result=0
    
number=int(input('please enter your number:'))
while i<=number:
   result=result+i
   i=i+1
print(result)



#--------------------------20----------------------------





number=int(input('please enter your number:'))
while number<1 or number>100:
    number=int(input('please enter your num'))
    
print(number)
    
    
    
    
#--------------------------21----------------------------

result=1
    
number=int(input('please enter your number:'))
while number>0 or number<0:
    number=int(input('please enter your number:'))
    result=result+number
    if number==0:
        print(result)


#---------------------------21----------------------------

result=1
number=int(input('please enter your number:'))
while True:
    if number>0 or number<0:
        number=int(input('please enter your number:'))
        result=result+number
    else:
        print(result)
        break



#----------------------------22---------------------------



password="python123"
user_pass=input('please enter your password:')
while password!= user_pass:
    user_pass=input('please enter your password:')
    if user_pass==password:
        print('login succesful')





#--------------------------22------------------------------





password="python123"
user_pass=input('please enter your password:')
while True:
    if user_pass!=password:
        user_pass=input('please enter your password:')
    else:
        print('login succesful')
        break





#---------------------------23--------------------------
    
    
  
password ='admin123'
count = 0 
while True:
    if count>=3:
        print('account locked')
        break
        
    else:
        user_password = input('please enter your pass:')
        
        if user_password==password:
            print('login successfully')
            #count = 0
            break
        else:
            count = count + 1
            print('tedade baghimonde:',3-count)
    
    
    
    
#------------------------24-------------------


secret_number=15
while True:
    user_num=int(input('please enter your num:'))
    if user_num==secret_number:
        print('succesful')
        break
    elif user_num>secret_number:
        print('too high')
        
    elif user_num<secret_number:
        print('too low')
        
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    


