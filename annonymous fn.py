#annonymous function

'''def f(x):
    print(2*x+5)
f(5)'''

'''a=lambda x,y:x*y
print(a(4,5))'''

'''a=int(input())
b=int(input())
c=lambda a,b:a*b
print(c(a,b))'''


'''a="codegnan"
b=lambda a:a.upper()
print(b(a))'''

'''a=lambda a:a.upper()
print(a("codegnan"))

b="python course"
c=lambda a:a.title()
print(c(b))'''

'''#firstname+lastname=fullname
a=input("first name")
b=input("last name")
fullname=lambda a,b:(a+" "+b).title()
print(fullname(a,b))'''

'''a,b=(x for x in input("enter the names").split(","))
fullname=lambda a,b:(a+" "+b).title()
print(fullname(a,b))'''


#filter()
a=[10,20,23,25,35,65,76,45,49,80,69]
#print all even numbers
'''for i in a:
    if i%2==0:
        print(i)'''

b=list(filter(lambda x:x%2==0,a))
print(b)

b=list(filter(lambda x:x%2!=0,a))
print(b)




    


