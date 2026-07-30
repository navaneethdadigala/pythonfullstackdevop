#math Module
'''import math
print(math.pi)
print(math.pi*3)
print(math.sqrt(2))
print(math.pow(2,2))
print(math.log(10))
print(math.tan(45))
print(math.cos(60))
print(math.sin(30))
print(math.ceil(4.9))
print(math.floor(6.9))'''


'''from math import pi,sqrt,log,tan
print(pi)
print(sqrt(5))
print(log(20))
print(tan(45))'''


#sys module
'''import sys
print(sys.path)
print(sys.version)'''

#os module
'''import os
print(os.path)
print(os.getcwd())
print(os.listdir())
print(os.chdir("C:\\Users\\Navaneeth\\Downloads"))
print(os.listdir())
print(os.mkdir("june05"))'''

#random module
'''==>random module is use to gen the random num in python and randind fn is used and this function is defined in random module.'''

'''import random
a=random.sample(range(20,40),10)
print(a)'''

'''import random
a=random.randint(20,50)
print(a)'''


#choice method
'''import random
a=[10,20,40,50,59,60]
b=random.choice(a)
print(b)'''


import random
while True:
    input("Enter the roll of dice")
    a = random.randint(1,6)
    print(a)
    option=input("Roll again? (y/n)")
    if option=="y":
        continue
    elif option=="n":
        break
    else:
        print("invalid option")



