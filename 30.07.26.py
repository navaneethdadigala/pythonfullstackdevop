#EXCEPTION HANDLING

#Try block, Catch block, Else block, Finally block

'''while True:

    try:
        a=int(input("enter a value"))
        b=int(input("enter b value"))
        c=a//b
        print(c)
    except:
        print("exception raised")
    else:
        print("no excpetion")
    finally:
        print("programs ends")'''

#Regular Expreesions
'''-->RE exp are powerful tools(module) ml in pyhton which is mainly used to find a pattern within a given string or statements or files and mainly used for text manupilations'''

#rstring=nothing will change in printing value
'''a="codegnan\nis\tin\nvija"
print(a)'''

#rstring
'''a=r"codegnan\nis\tin\nvija"
print(a)'''

#compile(),search(),findall(),split(),sub()

#sequence characters
'''\w->it matches alphanumeric
\W->it matches non-alphanumeric
\d->it matches any digits
\D->it matches non-digits
\s->it represents white spaces
\S->it represenst non-whites spaces'''

#compile()
import re
a="mat map cap cup money cash cat dog mug donkey maths"
'''b=re.compile(r"m\w\w\w\w")
print(b)

#search()
c=b.search(a)
print(a)

c=re.search(r"m\w+",a)
print(c)'''

#findall()
'''d=re.findall(r"m\w+",a)
print(*d)'''

#split()
'''e=re.split(r"m",a)
print(e)

f=re.split(r"\S",a)
print(f)'''

#sub()
'''g=re.sub(r"m","a",a)
print(g)

h=re.findall(r"\d",a)
print(h)'''

#\d:
'''c=" year 2026 month 7 date 30"
d=re.findall(r"\d+",c)
print(d)'''

c=" year 2026 month 7 date 30"
d=re.findall(r"\D+",c)
print(d)






