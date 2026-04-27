#For loop that executes a countdown from 10 to 0, printing each number on a new line with a delay. 

import time
for i in range(10, -1, -1):
    print(i)
    time.sleep(1.5)  # Delay of 2 seconds between each number
print("Rebooting Router....")