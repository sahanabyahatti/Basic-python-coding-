# 7.sum of numbers (1 to N)
n = int(input("Enter anumber N: "))
total_sum = 0
for i in range(1, n+1):
    total_sum += i
print("sum from 1 to", n,"is:", total_sum)
