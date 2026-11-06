#Name:cody
#Class: 6th Hour
#Assignment: HW14
import time
import random

#1. Create a while loop with variable i that counts down from 5 to 0 and then prints
#"Hello World!" at the end.
i = 5
while i >= 0:
    print(i)
    time.sleep(1)
    i -= 1
else:
    print("Hello World!")
#2. Create a while loop that prints only even numbers between 1 and 30 (HINT: modulo).
l = 1
while l < 30:
    l += 1
    if l % 2 == 0:
        print(l)

#3. Create a while loop that prints from 1 to 30 and continues (skips the number) if the
#number is divisible by 3.
b = 1
while b < 30:
    b += 1
    if b % 3 == 0:
        continue
    else  :
        print(b)
#4. Create a while loop that randomly generates a number between 1 and 6, prints the result,
#and then breaks the loop if it's a 1.

#5. Create a while loop that asks for a number input until the user inputs the number 0.