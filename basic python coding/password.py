# 2.7 password check with multiple attempts
correct_password = "admin123"
user_input = input("Enter the password: ")
if user_input == correct_password:
    print("Access granted!")
    print("Welcome to the system")
else:
    print("Wrong password. Try again.")

