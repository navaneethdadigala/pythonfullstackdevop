#map()
'''a=[2,4,6,7,8,10,12,14,16,20]
b=[1,3,5,7,9,10,13,16,17,21]
c=list(map(max,a,b))
print(c)
d=list(map(min,a,b))
print(d)'''

'''a=input("enter key and value pairs")
b=dict(i.split(":") for i in a.split(" "))
print(b)'''


#BMI calculator

'''weight=float(input("enter body weight"))
if weight < 18.5:
    print("Underweight")
elif weight <= 24.5:
    print("Healthy Weight")
elif weight <= 29.5:
    print("Overweight")
else:
    print("Obesity")'''

'''def BMI(weight):
    if weight < 18.5:
        return "Underweight"
    elif weight <= 24.5:
        return "Healthy Weight"
    elif weight <= 29.5:
        return "Overweight"
    else:
        return "Obesity"

weights = list(map(float, input("Enter weights separated by space: ").split(",")))
result = list(map(category, weights))
print(result)'''

'''weight = float(input("Enter your weight (kg): "))
height = float(input("Enter your height (m): "))
bmi = weight / (height * height)
print("Your BMI is:", round(bmi, 2))
if bmi < 18.5:
    print("Underweight")
elif bmi <= 24.5:
    print("Healthy Weight")
elif bmi <= 29.5:
    print("Overweight")
else:
    print("Obesity")'''


while True:
    height=float(input("enter the height"))
    weight=float(input("enter the weight"))
    bmi=weight/(height)**2
    if bmi<=18.5:
        print("under weight")
    elif bmi>18.5 and bmi<=24.5:
        print("healthy weight")
    elif bmi>24.5 and bmi<=29.5:
        print("over weight")
    elif bmi>30:
        print("obesity")
