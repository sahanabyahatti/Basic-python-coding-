# 2.4 count digits in a number
num = int(input("Enter a number: "))
temp_num = abs(num)
count = 0
if temp_num == 0:
    count = 1
else:    
    while temp_num > 0:
        temp_num = temp_num // 10
        count += 1
    print("Total digits: ", count)