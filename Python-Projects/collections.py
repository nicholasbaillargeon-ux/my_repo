a =[10,20,30,40,50]
#add elements to a list
a.append(50)
a.append(5)
a.append(6)
a.append(7)
print(a)
#remove elements from a list
a.remove(50)
print(a)
#if you ask to remove an element not in the list, it gives an error
#This is the safer way to do it without getting an error
if 99 in a:
    a.remove(99)
#If we use pop, it pops off the last element on the list
a.pop()
print(a)
#Remove element i+2
a.pop(2)
print(a)

#sort a list and reverse a list
a.sort()
print(a)
a.reverse()
print(a)

#slice a list
slice=a[2:4]
print(a,slice)

#assign a list to a new list
b=a
print(a,b)
b[0]=99
print(b,a)

b=a.copy()
#makes a copy of a from beginning to end
b=a[:]
#negative indexing
print(b[-2])

empty=[]
empty.append(5)
for val in a:
    if val>=20 and val<=100:
        empty.append(val)
print(empty)


empty=[0]*5 # makes a list with an intial size of 5 elements with values 0
print(empty)
empty[0] = 50
print(empty)

squares=[]
for i in range(1,10):
    squares.append(i*i)
print(squares)

#list comprehension, more compact, faster way to type code
squares = [i*i for i in range(1,10)]
print(squares)


squares = [x*x for x in range(1,10) if x%2==0]
print(squares)

#for list you append, set use add // set DOES NOT allow duplicates 
aset=set()
aset.add(1)
aset.add(1)
aset.add(2)
aset.add(3)
aset.add(4)
print(aset)
no_dups = set([1,1,1,2,2,2,33,3,3,3]) #Convert a list to a set, no duplicates are produced.
print(no_dups)

#Dictionary is a data structure used to map a set of keys to their values. (Look up values, count occurences, store a record of related values)
fav_foods={'Kathleen':'Tacos','Steve':'Pizza','Savanna':'Fries','Nick':'Bagels',
          'Fred':'pasta'}
print(fav_foods)
#use a key to get an output from the dictionary, make sure the key(name in this case) is in the dicitionary
food=fav_foods['Kathleen']
print(food)

if 'dan' in fav_foods:
    food=fav_foods['dan'] = 'brownies'
else:
    fav_foods['dan']='brownies'

#get function, if it does not exist, by using the get function can implement it
food=fav_foods.get('bob','pizza')
print(food)

#iterate through a dictionary
for key,value in fav_foods.items():
    print(key,value)

for key in fav_foods:
    print(key)

