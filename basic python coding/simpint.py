# 2.2 simple interest calculator
p = float(input("Enter the Prinicipal amount: "))
r = float(input("Enter the Rate of interest: "))
t = float(input("Enter time(in years): "))
si = (p * r * t) / 100
print(f"The Simple Interest is:{si}")