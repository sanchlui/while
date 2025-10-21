# password_simulator.py
print("=== Password Entry Simulator ===")
password = "im the best"
attempt = 0
user_input = input("enter your password: ")

while user_input != password and attempt < 2:
    attempt += 1
    print("Incorrect! Try Again")
    user_input = input("enter your password: ")

if user_input == password:
    print("access granted")
else:
    print("access denied")

