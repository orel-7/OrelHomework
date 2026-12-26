#by orel gold from ט'4 21/12/2026 חלק 2      תרגילים 7-20
age=int(input("גיל ")) #תרגיל 7
tickets=int(input("כמות כרטיסים "))
if age<12:
    price=20
elif age>=12 and age<=17:
    price=30
else:
    price=45
print(price*tickets)

numbers=[4,8,15,16,23,42] #תרגיל 8
num=int(input(""))
if num in numbers:
    print("Found")
else:
    print("Not found")

for i in range(4,41,4): #תרגיל 9
    print(i)

numbers=[3,7,2,9,5] #תרגיל 10
for n in numbers:
    print(n+10)

names=[] #תרגיל 11
for i in range(3):
    name=input("")
    names.append(name)
print(names)

sum_num=0 #תרגיל 12
for i in range(1,11):
    sum_num+=i
print(sum_num)

text=input("") #תרגיל 13
count_a=0
count_b=0
for ch in text:
    if ch=="a":
        count_a+=1
    elif ch=="b":
        count_b+=1
print("a:",count_a)
print("b:",count_b)

text=input("") #תרגיל 14
new_text=""
for ch in text:
    if ch=="a":
        new_text+="*"
    else:
        new_text+=ch
print(new_text)

numbers=[8,3,12,5,6,7,10] #תרגיל 15
even_sum=0
odd_sum=0
for n in numbers:
    if n%2==0:
        even_sum+=n
    else:
        odd_sum+=n
print("Even sum:",even_sum)
print("Odd sum:",odd_sum)
print("Difference:",even_sum-odd_sum)

numbers=[12,-5,8,0,-3,20,4] #תרגיל 16
pos_sum=0
pos_count=0
for n in numbers:
    if n>0:
        pos_sum+=n
        pos_count+=1
if pos_count>0:
    print(pos_sum/pos_count)
else:
    print("אין מספרים חיוביים ברשימה")

def distance(a,b): #תרגיל 17
    if a>=b:
        return a-b
    else:
        return b-a

print(distance(12,5))
print(distance(5,12))
print(distance(-4,6))
print(distance(8,8))

def digits_check(num): #תרגיל 18
    if num<100 or num>999:
        return False
    a=num//100
    b=(num//10)%10
    c=num%10
    if a!=b and a!=c and b!=c:
        return True
    else:
        return False

num=int(input(""))
print(digits_check(num))

def filter_grades(grades,pass_grade): #תרגיל 19
    new_grades=[]
    for g in grades:
        if g>=pass_grade:
            new_grades.append(g)
    return new_grades

grades=[45,80,55,92,30,67,100]
print(filter_grades(grades,55))
print(filter_grades(grades,85))

def multiply_numbers(numbers,div): #תרגיל 20
    new_list=[]
    for n in numbers:
        if n%div==0:
            new_list.append(n*2)
        else:
            new_list.append(n)
    return new_list

numbers=[3,4,6,7,9,12]
print(multiply_numbers(numbers,3))
print(multiply_numbers(numbers,2))
print(numbers)