# i = 1
# while i <= 10:
#     print(i)
#     i = i + 1

# x = 2
# while x <= 20:
#     print(x)
#     x = x + 2

# x = 10
# while x >= 1:
#     print(x)
#     x = x - 1
# else:
#     print("Happy New Year!")

# i = 1
# while i <= 10:
#     print(i)
#     if i == 5:
#         break
#     i += 1

# i = 0
# while i < 10:
#     i += 1
#     if i == 5:
#         continue
#     print(i)

# x = 0
# while x < 15:
#     x += 1
#     if x % 2 != 0:
#         continue
#     print(x)

# i = 1
# while i <= 10:
#     print(i)
#     if i == 4: 
#         break
#     i += 1
# else:
#     print("Successfully Completed")
balance = 10000

while True:
    amount = int(input("Enter a withdrawal amount: "))

    if amount == 0:
        break

    elif amount < 0:
        print("Invalid amount!")

    elif amount > balance:
        print("Insufficient Balance!")

    else:
        balance -= amount
        print(f"Current Balance: {balance}")

print("Thank you for using our services!")
