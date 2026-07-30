#dice code
'''import random
while True:
    input("enter the dice code")
    a = random.randint(1,6)
    print(a)
    option=input("Roll again? (y/n)")
    if option=="y":
        continue
    elif option=="n":
        break
    else:
        print("invalid option")'''

#calender MODULE
'''import calendar
year=2026
month=7
print(calendar.month(year,month))'''

'''import calendar
year=2026
print(calendar.calendar(month))'''

#date
'''from datetime import date
a=date.today()
print(a)

import datetime
a=datetime.datetime.now()
print(a)'''

'''import time
a=time.time()
print(a)

b=time.localtime(a)
print(b)

print(f"today date is {b.tm_mday}-{b.tm_mon}-{b.tm_year}-{b.tm_hour}-{b.tm_min}-{b.tm_sec}")

print(f"day is {b.tm_wday}-{b.tm_yday}-{b.tm_isdst}")'''

'''import random
import time
a = int(input("How many numbers to display"))
for i in range(a):
    time.sleep(2)
    print(random.randint(0, 9))'''





