import os
import time
import msvcrt

class bcolors:
    RED = '\033[91m'
    GREEN = '\033[92m'
    BLUE = '\033[94m'
    END = '\033[0m'

print(bcolors.GREEN + "Start..." + bcolors.END)
time.sleep(1)

os.system('cls')

print(bcolors.BLUE + "Laddar..." + bcolors.END)
time.sleep(2)

os.system('cls')

for i in range(3, 0, -1):
    print(bcolors.RED + str(i) + bcolors.END)
    time.sleep(1)

print(bcolors.GREEN + "Tryck valfri knapp" + bcolors.END)
msvcrt.getwch()

os.system('cls')

print(bcolors.BLUE + "Hej då!" + bcolors.END)
msvcrt.getwch()