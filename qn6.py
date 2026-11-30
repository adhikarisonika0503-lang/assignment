registered_users = ["ram", "sita", "hari", "gita"]
username = input("Enter a new username: ")
print("Username is already registered:", registered_users.count(username) > 0)
print("Username is available:", registered_users.count(username) == 0)