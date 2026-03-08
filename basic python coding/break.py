# 9. break example
while True:
    num = int(input("Enter a number(enter 0 to stop):"))
    if num == 0:
        print("You entered 0. stopping the loop...")
        break
    print(f"You entered: {num}")
    print("Loop has ended.")
