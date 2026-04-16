print("Hello World!")

# single line comment 
'''
comment line 1
comment line 2
''' 

#if you want to comment things out, highlight whatever it is, and do cntrl /, can revert it back doing the same thing

x=10  
y=1
z=2

#in python, do not need to declare data types
x=10
y=1.5
z=2
x="hello"

#when doing a mathematical operation, always will get a decimal
x=100/10
print(x)

#if you do not want this, do //
x=100//10
print(x)


x=100/10
print(x)
y=1.5
x=int(y)
print(x)
#search python documentation to see all built in functions of Python

min_value=min(1,3) #min value
min_value=min([4,3,5,6]) #min value of a list
r=2**4 #takes number of the base, raises it to the power of 4
r=pow(2,4)
print (r)

#if statements and for loops
if x>10:
    x=5
    y=100

if x>10 and y<5:
    x=0
    y=100

if x >10 or y>20:
    x=0
    y=100

if x>10:
    print("x")
elif y>10: #else if
    print("y")
else:
    print("neither")

for i in range(5): #increments by 1 goes 0,1,2,3,4, same as in C++, int i = 0; i<5; i++;
    print(i)

lst=[1,2,3,4,5] #list/array function
for i in range(len(lst)): #length of the list is the range
    print(i, lst[i]) 

lst=[1,2,3,4,5] #list/array function, up to but not including
for i in range(1, len(lst), 2): #length of the list is the range, increments by 1 and then 2,
    print(i, lst[i]) 

lst=[1,2,3,4,5] 
for i in range(len(lst)-1, 0, -1): #starts at end of the list of 5, going through but not including 0, decrementing by 1. If you want to get 0 to print, change 0 wuth -1.
    print(i, lst[i]) 

#for loops
for i, val in enumerate(lst): #enumerate allows you to go through the entire list.
    print(i,val) #list, where you need the index and value.

for value in lst:
    print(value)

#while loops
    count = 0 
    while count<10:
        print(count)
        count+=1 # i+=1 or count+=1, allows for incrementation/decrementation 

#In Class exercise 1: Write a for loop to print all numbers from 1 to 20 that are divisible by 3.
for i in range(1,21):
    if i%3 == 0:
        print(i)

#In Class Exercise 2: Write a while loop that calculates the sum of all even numbers between 1 and 50 (inclusive). Print the result. 
count=1
sum_even=0
while count<=50:
    if count%2==0:
        sum_even+=count
    count+=1
print(sum_even)    

#In Class Exercise 3: Exercise 3: List Manipulation 
#You are given a list of numbers: 
#numbers = [5, 8, 2, 15, 10, 3, 7] 
#Use a for loop to print the numbers greater than 5.

numbers =[5,8,2,15,10,3,7]
for num in numbers:
    if num>5:
        print(num,end=" ")
print()

# #In Class challenge problem You are given a list of numbers: 
# numbers = [1,2,3,4,5] 
# Create a new list that stores a running sum of numbers. The running sum list should hold the values: 
# [1,3,6,10,15]. 
# Use running_sum=[] to create an empty list. 
# Use append to add numbers to a list.  
# For example, running_sum.append(numbers[0]) to add the first number to it.
lst=[1,2,3,4,5]
lst2=[]
lst2.append(lst[0])
for i in range(1,len(lst)):
    lst2.append(lst2[i-1]+lst[i])
print(lst2)


#Functions
def hello():
    print("Hello World!")
hello()

def greeting(name="buddy"):
    print("Hello", name)
greeting("Bob")
greeting()

# In Class Exercise Swap elements 
# Write a function called swap that takes a list of elements and swaps the first and last elements. For 
# example, if the input to the function is [0,3,8,4,5] the swapped list would be [5,3,8,4,0]. You do not need 
# to return the list. Test the function like this: 
# lst=[0,3,8,4,5] 
# swap(lst) 
# print(lst) 
# Test your function with another list to confirm it works on all input.

def swap(lst):
    tmp=lst[0]
    lst[0]=lst[len(lst)-1]
    lst[len(lst)-1]=tmp
lst=[0,3,8,4,5]
swap(lst)
print(lst)

#strings

demo ="Bob's email address is"
email="bob@gmail.com"
my_string=demo+" "+email
print(my_string)

for c in demo:
    print(c)
last_char=email[-1]
print(last_char)

if "gmail" in email:
    print("has a gmail address")

#string slicing 
domain = email[4: ] #from the 4th character to the end of the string
print(domain)

