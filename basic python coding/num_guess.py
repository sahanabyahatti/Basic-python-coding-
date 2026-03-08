# 2.9 Number guessing game
secret_number = 7
guess = int(input("Guess the secret number: "))
if guess == secret_number:
    print("Correct Guess")
else:
    print("Try Again")
