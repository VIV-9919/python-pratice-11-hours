# tuple
myTuple=(1,2,3,4,5,6,7,22,33,44,55)
studentTuple=("vivekanand", "random", "kundun")

print(myTuple)
print(studentTuple)
print(studentTuple[1])
print(studentTuple[0:2])
print(studentTuple[-1])
emptyTuple=()
print(type(emptyTuple))
print(type(myTuple))
print(type(studentTuple))
singleTuple=(1,)
print(type(singleTuple))

fruits=("apple", "banana", "orange")
print(fruits)
print(type(fruits))
print(fruits[2])
print(fruits)
# fruits[0]="grapes" # this will give error because tuple is immutable
