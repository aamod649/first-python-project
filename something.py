name= 'ram' #Raw
result=name.replace('r', 'R')
print(result)
#maketrans
#{key:value}
 #startswith endswith find index rfind rindex 
phone_number='+9779845674754'
result=phone_number.startswith('+977') 
print (result)

full_name='     laxman     devkota'
step1=full_name.lower()
step2=step1.strip()
step3=step2.split()
print('_'.join(step3))
