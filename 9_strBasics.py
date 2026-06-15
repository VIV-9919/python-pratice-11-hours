str1='vivekanand'
str2="this is my name"
str3='''python course by vivekanand'''
print(str1)
print(str2)
print(str3)
print(str1+str3)
print(len(str1))
#print(str1[2])
print(str2[1])

str="Davide"
length=len(str)
print(len(str))
print(str[3])
print(str[::-1])
print(str[:2])
print(str[1:3])
print(str[::-3])
print(str[2:4])
print(str[5::])
print(str.count("a"))

# escape sequence
print("hello\n world")
print("hello world")
print("hello \t world")

# imoji converter Basics version (no if , no loop)
msg=input("Enter your massage")
msg=msg.replace(":)", " ")
print(msg)