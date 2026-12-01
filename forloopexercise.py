fruits = ["apple","banana","orange","mango"]
for x in fruits:
    print(x)

for x in "python":
    print(x)

for x in range(1,11):
    print(x)

for x in range(2, 22, 2):
    print(x)

for x in range(10, 1, -1):
    print(x)

numbers = [1, 2, 3, 4, 5, 6, 7, 8]

for x in numbers:
    if x == 5:
        break
    print(x)
    

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

for x in numbers:
    if x == 5:
        continue
    print(x)

for x in range(1,6):
    print(x)
else:
    print("Loop Finished!")

colors = ["Red", "Blue", "Green"]
fruits = ["Apple", "Banana"]

for x in colors:
    for y in fruits:
        print(x,y)

z = 5
for i in range(1,11):
    x = i * z
    print(f"{z} x {i} = {x}")