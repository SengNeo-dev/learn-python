i = 1
while i < 6:
  print(i)
  i += 1

# while True:
#   print("Hello World")

i = 1
while i < 6:
  print(i)
  if i == 3:
    break
  i += 1

i = 0
while i < 6:
  i += 1
  if i == 3:
    continue
  print(i)

i = 1
while i < 6:
  print(i)
  i = i + 1
else:
  print("i is no longer less than 6")

# Create the i variable
i = 0
# While loop: print 1-6, skip 3 with continue
while i < 6:
	i += 1
	if i == 3:
	 continue
print(i)