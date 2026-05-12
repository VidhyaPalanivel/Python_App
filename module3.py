# The for loop and the else branch
for i in range(5):
    print(i)
else:
    print("else:", i)

i = 111
for i in range(2, 1):
    print(i)
else:
    print("else:", i)


#  The while loop and the else branch
i = 1
while i < 5:
    print(i)
    i += 1
else:
    print("else:", i)

print(" ")

i = 5
while i < 5:
    print(i)
    i += 1
else:
    print("else:", i)

# Prompt the user to enter a word it should eat the vowels
user_word = str(input("Please enter a word:"))
# and assign it to the user_word variable.
user_word = user_word.upper()

for letter in user_word:
    
    if letter == "A":
        continue
    elif letter == "E":
        continue
    elif letter == "I":
        continue
    elif letter == "O":
        continue
    elif letter == "U":
        continue
    else:
        print(letter)

    # Complete the body of the for loop.



# break - excercise
counter = 0
word = "chupacabra"

while True:
    secret_word = str(input("Please enter a secret exit word:"))
    
    if word == secret_word:
        print("You've successfully left the loop.")
        break
    else:
        counter += 1

print(" ")
print(" ")

# break - example

print("The break instruction:")
for i in range(1, 6):
    if i == 3:
        break
    print("Inside the loop.", i)
print("Outside the loop.")
print(" ")
print(" ")

# continue - example

print("\nThe continue instruction:")
for i in range(1, 6):
    if i == 3:
        continue
    print("Inside the loop.", i)
print("Outside the loop.")

print(" ")
print(" ")

#imported time module and used sleep method
import time

# Write a for loop that counts to five.
    # Body of the loop - print the loop iteration number and the word "Mississippi".
    # Body of the loop - use: time.sleep(1)
for i in range(1,6):
        print(i, "Mississippi")
        time.sleep(1)
    
# Write a print function with the final message.
print("Ready or not, here I come!")

#Let's have a look at a short program whose task is to write some of the first powers of two:
power = 1
for expo in range(16):
    print("2 to the power of", expo, "is", power)
    power *= 2

print(" ")
# there will be no output:
for i in range(1, 1):
    print("The value of i is currently", i)

for i in range(2, 1):
    print("The value of i is currently", i)
    
#First value 2 it starts, second value 8 (it ends before 8, i mean 7)
#third value is 3, it increments the value from 2 + 3, 5 + 3 such a way
for i in range(2, 8, 3):
    print("The value of i is currently", i)

print(" ")
#First value 2 it starts, second value 8 (it ends before 8, i mean 7)
for i in range(2, 8):
    print("The value of i is currently", i)

print(" ")
for i in range(10):
    print("The value of i is currently", i)

    
print(" ")
# Store the current largest number here.
largest_number = -999999999
 
# Input the first value.
number = int(input("Enter a number or type -1 to stop: "))
 
# If the number is not equal to -1, continue.
while number != -1:
    # Is number larger than largest_number?
    if number > largest_number:
        # Yes, update largest_number.
        largest_number = number
    # Input the next number.
    number = int(input("Enter a number or type -1 to stop: "))
 
# Print the largest number.
print("The largest number is:", largest_number)

# A program that reads a sequence of numbers
# and counts how many numbers are even and how many are odd.
# The program terminates when zero is entered.
 
odd_numbers = 0
even_numbers = 0
 
# Read the first number.
number = int(input("Enter a number or type 0 to stop: "))
 
# 0 terminates execution.
while number != 0:
    # Check if the number is odd.
    if number % 2 == 1:
        # Increase the odd_numbers counter.
        odd_numbers += 1
    else:
        # Increase the even_numbers counter.
        even_numbers += 1
    # Read the next number.
    number = int(input("Enter a number or type 0 to stop: "))
 
# Print results.
print("Odd numbers count:", odd_numbers)
print("Even numbers count:", even_numbers)

counter = 5
while counter != 0:
    print("Inside the loop.", counter)
    counter -= 1
print("Outside the loop.", counter)

counter = 5
while counter:
        print("Inside the loop.", counter)
        counter -= 1
print("Outside the loop.", counter)

secret_number = 777

print(
"""
+================================+
| Welcome to my game, muggle!    |
| Enter an integer number        |
| and guess what number I've     |
| picked for you.                |
| So, what is the secret number? |
+================================+
""")
guess_number = int(input("Please guess and enter the secret number:"))

while secret_number != guess_number:
    print("Ha ha! You're stuck in my loop!")
    
print("Well done, muggle! You are free now.")


        
