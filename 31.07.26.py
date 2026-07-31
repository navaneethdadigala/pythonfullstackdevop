#FILE HANDLING

#write()
'''a=open("navi.txt","w")
a.write("codegnan it solutions")
a.close()'''

'''a=open("navi.txt","w")
a.write("python")
a.close()'''

'''a=open("navi.txt","a")
a.write("fullstack")
a.close()'''

'''a=open("navi.txt","a")
a.write(input())
a.close()'''

'''a=open("navi.txt","w")
b=input("data")
a.write(b)
a.close()'''

#read()
'''a=open("navi.txt")
#print(a.read())#it will display entire content
#print(a.readline())#it will display first line 
#print(a.readlines())#it will display with \n
print(a.read(20))'''

#writelines() => it makes every object side by side
'''names=["navaneeth","karthik","arjun","shiva"]
a=open("navi.txt","w")
a.writelines(names)
a.close()'''

'''names=["navaneeth","karthik","arjun","shiva"]
a=open("navi.txt","w")
a.writelines("\n".join(names))
a.close()'''

'''a=open("30.07.26.py")
print(a.read())'''

a=open("C:\\Users\\Navaneeth\\OneDrive\\Documents\\ErrorHandling.py")
print(a.read())







