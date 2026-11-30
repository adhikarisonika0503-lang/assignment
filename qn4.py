stored_username = "ram"
stored_password = "python123"

username = input("Enter username: ")
password = input("Enter password: ")

both_correct = username == stored_username and password == stored_password
print("Both username and password are correct:", both_correct)

username_incorrect = username != stored_username
print("Username is incorrect:", username_incorrect)

password_incorrect = password != stored_password
print("Password is incorrect:", password_incorrect)