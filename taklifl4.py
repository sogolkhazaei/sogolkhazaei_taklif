#------------------------1------------------------------

number=int(input('adad khod ra vared konid:'))
if number>0:
    print('adad mosbate')
elif number==0:
    print('adad sefre')
else:
    print('adad manfi')
if number%2==0:
    print('adad zoje')
else:
    print('adad farde')




#-------------------------2------------------------------

battery_charge=int(input('darsade charge ra vared konid:'))
if battery_charge<20:
    print('charger ra vasl konid')
print('barresi tamam shod')


#-------------------------3----------------------------

mojoodi=int(input('tedad moasoole mojood ra vare konid:'))
if mojoodi>0:
    print('emkan kharid vojood darad')
else:
    print("mahsool namojood ast")
    
    
#-------------------------4----------------------------
product_price=int(input('gheimat mahsool ra vared konid(toman):'))
if product_price>=1000000:
    gheimat_nahaei=product_price
    print('ersal raigan')
elif product_price<1000000 and product_price>=500000:
    print('hazine ersal:30000')
else:
    print('hazine ersal : 60000')
    
#--------------------------5------------------------------
password=input('ramze khod ra vared konid:')
if password.isdigit():
    print('ramz faghat adad hast')
if len(password)<8:
    print('password kootah hast')
if  ' ' in password:
    print('az space estefade nakonid')
else:
    print('password confirmed')
    
#=========================================

password=input('please enter your password:')
if password.isdigit():
    print('ramz faghat adad hast')
elif len(password)<8:
    print('passwword kootah')
elif ' ' in password:
    print('space estefade nakonid')
else:
    print('password confirmed')
    

#---------------------------6-------------------------

students=['sogol','zahra','sogand']
user=input('enter your name:')
password='PYTHON123'
if user in students:
    user_password=input('enter your password:')
    if user_password.upper()==password:
        print('khosh amadid')
    else:
        print('password eshtebah')
else:
    print('user not found')




#-------------------------7-----------------------

number1=int(input('please enter first number:'))
number2=int(input('please enter second number:'))
function=input('please enter your function:')
if function=='jam':
    result=number1+number2
    print(result)

if function=='tafrigh':
    result=number1-number2
    print(result)

if function=='zarb':
    result=number1*number2
    print(result)

if function=='taghsim':
    result=number1/number2
    print(result)

























