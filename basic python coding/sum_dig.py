# 2.5 sum of digits
num = int(input("Enter a number: "))
total = 0
while num > 0:
    total += num % 10
    num //= 10
print("Sumof digits:", total)    