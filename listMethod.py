# list are mutuable

marks=[99,100,33,88]
print(marks[2])

# modification
marks[2]=89
print(marks)

# list are immutable
name="vivekanand"
#name[2]="h"
print(name)
print(max(marks))
print(min(marks))
marks.append(93)
print(marks)
marks.sort()
print(marks)