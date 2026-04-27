userInput = input("Enter Port Number: ")

try:
    userInput = int(userInput)
 
    if (userInput == 80):
        print("Port Service: HTTP")
    elif (userInput == 443):
        print("Port Service: HTTPS")
    else:
        print("Port Service = Unknown Port Number")

except ValueError:
    print("Port Service = Invalid Port Number")
    exit()
