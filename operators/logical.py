# Logical AND
host = "127.0.0.1"
port = 80
auth = False

if port == 80 and not auth:
    print("Guest Access Granted!")
elif host == "127.0.0.1" and port == 80 and auth:
    print("Admin Access Granted!")
else:
    print("Access Denied!")


# Logical OR
primary_up = False
backup_up = True

if primary_up or backup_up:
    print("Network is reachable!")
else:
    print("Network is not reachable!")

