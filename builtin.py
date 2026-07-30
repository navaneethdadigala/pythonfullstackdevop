'''a="codegnan"
b=dict.fromkeys(a,"navi")
print(a)
print(b)

b["d"]="karthik"
print(b)'''
'''#print(dir())
print("___builtins___")
print(dir("__builtins__"))'''
#eval()
'''while True():
    a=int(input("a value"))
    b=int(input("b value"))
    print(a+b)'''

#zip() -> we can combine multiple collections into single collections

'''a=[10,20,30,40,50]
names=["navi","shiva","karthitk","vamshi","kiran"]
print(a+names)'''

'''b=zip(a,names)
print(b)'''

'''c=list(zip(a,names))
print(c)

c=tuple(zip(a,names))
print(c)

c=set(zip(a,names))
print(c)

c=dict(zip(a,names))
print(c)'''

#enumerate()->we can give counter to the collection
'''names=["navi","shiva","karthitk","vamshi","kiran"]

b=dict(enumerate(names))
print(b)

b=dict(enumerate(names,100))
print(b)

b=list(enumerate(names,10))
print(b)

b=tuple(enumerate(names,20))
print(b)

b=set(enumerate(names,50))
print(b)'''


#ASCII
#chr(),ord()

'''print(chr(65))
print(chr(90))
print(chr(91))

#ord()

''for i in range(65,91):
    print(chr(i),end=" ")

for i in range(97,123):
    print(chr(i),end=" ")'''

'''a=input("enter the name")
for i in a:
    print(i,"-",ord(i))'''

#max(),min(),sum()

'''print(max(2, 4, 30, 5, 6))
print(min(3, 6, 8, 2, 9))
print(sum([3, 5]))'''


n=int(input("Enter number of students: "))
total=0
max=0
min=100
for i in range(1, n + 1):
    m=int(input(f"Enter marks of Student {i}: "))
    total+= m
    if m > max:
        max = m
    if m < min:
        min = m
avg=total/n
print("Total Students :", n)
print("Total Marks    :", total)
print("Average Marks  :", avg)
print("Highest Marks  :", max)
print("Lowest Marks   :", min)




















