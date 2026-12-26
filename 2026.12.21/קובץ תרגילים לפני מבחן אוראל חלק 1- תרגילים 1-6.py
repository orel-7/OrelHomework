#by orel gold from ט'4 20/12/2026
y=int(input("year "))     #תרגיל 1
print(2026-y)

num=int(input("num "))    #תרגיל 2
print(num**2)

a=int(input(""))          #תרגיל 3 
print("bags: ",a//5)
print("remaining",a%5)
      
pasword=input()           #תרגיל 4 
if pasword in "python123":
    print("Access granted")
else:
    print("Access denied")

num=int(input(""))        #תרגיל 5
if num%6==0:
    print("True")
else:
    print("False")
    
paynoshup=int(input("")) #תרגיל 6 
if paynoshup<=100:
    paynoshup+=30
elif paynoshup<=200 and paynoshup>=100:
    paynoshup+=15

print(paynoshup)

age=int(input(("גיל"))) #תרגיל 7
