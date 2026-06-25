# 1. Write a program that prompts the user to input a series of numbers until they
#    input a duplicate number. Use a while loop to check for duplicates.
number = []
while (num := int(input('enter any number. '))) not in number:
    number.append(num)

print("Duplicate:",num)
print("Numbers typed:",number)

# 2. Write a program that prompts the user to enter a positive integer. It then
#    calculates and prints the factorial of that number using a while loop.
number = int(input("enter a number. "))
num=number
factorial=1

while num > 0:
    factorial*=num
    num-=1
print(f"factorial of number {number} is {factorial}")


# 3. Write a program that accepts a number from the user and calculates the sum of
#    all numbers from 1 up to that number.
num=int(input("enter a number. "))
total=0
while num>0:
    total+=num
    num-=1
print(total)


# 4. Given a list of numbers, use a loop to count how many times a specific number for
#    example 10 appears.

list=[1,2,3,5,3,4,5,2,3,4]
count={}
for i in list:
   if i in count:
      count[i]+=1
   else:
      count[i]=1

print(count)



# 5. Write a program that counts the total number of vowels and consonants in a given
#    sentence, ignoring spaces and special characters.
sentence = "Almost Heaven, West Virginia Blue Ridge Mountains, Shenandoah River"
vowel=0 
consonant=0
sentence = sentence.lower()

for i in sentence:
    
    if i.isalpha(): 
        if i in ('a','e','i','o','u'):
            vowel += 1
        else:
            consonant += 1

print('vowel=',vowel)
print('consonant=',consonant)


# 6. Write a program to count the total number of digits in a given integer.

sentence="The Apollo 11 mission successfully landed humans on the moon in 1969."
total_digits=0
for i in sentence:
    if i.isdigit:
        total_digits+=1
print("total digits in the sentence,",total_digits)


# 7. Generate a sequence until it reaches 1. If you start with any positive integer n, and
#    if n is even, divide it by 2; if n is odd, multiply it by 3 and add 1. Repeat the process.
#    The sequence will always eventually reach 1. Write a program to print this
#    sequence for a given number.
#    given input: n = 6
#    expected output: 6, 3, 10, 5, 16, 8, 4, 2, 1

num = int(input("Enter a number: "))
output = []

while num > 1:
    if num % 2 == 0:
        num = num // 2  
        output.append(num)
    else:
        num = (num * 3) + 1 
        output.append(num)

print(output)


# 8. Print alphabet Series from A–Z
a = 65
while a != 90:
    print(chr(a),end=' ')
    a+=1
 
for i in range(ord('A'), ord('Z') + 1):
    print(chr(i), end=" ")

# 9. Write a program that prompts the user for a starting integer and an ending integer.
#    Use a while loop to print all numbers between them, inclusive.

num_1= int(input('enter a starting  number. '))
num_2= int(input('enter the ending number. '))
if num_1 == num_2:
    print(num_1)

elif num_1 < num_2:
    while num_1 <= num_2:
        print(num_1, end=' ')
        num_1+=1

elif num_1 > num_2:
    while num_1 >= num_2:
        print(num_1, end=' ')
        num_1-=1


# 10. Write a program that prints all odd numbers between 1 and 50 in descending
#     order from 49 down to 1 using a while loop.

a=49
b=1
while a >= b:
    if a % 2 != 0:
        print(a, end=' ')
    a -= 1  

# 11. Write a program that prints all multiples of 7 between 1 and 100.
a=1
multiple=7*a
while multiple in range(1,101):
    print(multiple,sep=' ')
    a+=1
    multiple=7*a


# 12. Write a program that continuously prompts the user to input numbers. The loop
#     should terminate immediately when the user enters 0. Afterward, print the total
#     sum of all numbers entered excluding the 0.

numbers=[]
while (num:=int(input("enter a number. "))) != 0:
    numbers.append(num)

sum=0
for i in numbers:
    sum += i

print(sum)


# 13. Write a program that asks a user to enter their age. If the input is less than 0 or
#     greater than 120, print invalid age and prompt them again. The loop should
#     repeat until a valid age is provided.

while 0 < (age:=int(input("enter your age. "))) < 120:
    continue

print('invalid age')

# 14. Write a program that allows a teacher to input student scores one by one. The loop
#     ends when the teacher types -1. The program should then calculate and display
#     the average score.

avg_score = 0
a=1
while (score:= int(input("enter score of the stuents. "))) != -1:
    avg_score+=score
    a+=1
score=avg_score/a
print(score)

# 15. Write a program that simulates a login screen. Give the user a maximum of 3
#     attempts to type the correct password for example secret123. If they fail 3 times,
#     print access denied, if they succeed early, print access granted and exit the loop.

attempts = 0

while (password := input("Enter the password: ")) != 'secret123':
    attempts += 1
    if attempts < 3:
        print('Password incorrect.')
    else:
        print('Maximum attempts reached.')
        break
else:
    print("You have logged in successfully!")

# 16. Write a program that takes an integer input and constructs a new integer that is
#     the exact reverse of the input for example input is 582 outputs the actual integer
#     285.

num = int(input("Enter an integer: "))

sign = 1
if num < 0:
    sign = -1
    num = abs(num)

reversed_num = 0

while num > 0:
    digit = num % 10
    reversed_num = (reversed_num * 10) + digit
    num = num // 10

# Restore the sign if the original number was negative
reversed_num *= sign

print("Reversed integer:", reversed_num)



# 17. Write a program that uses a while loop to print the first n terms of the Fibonacci
# sequence 0, 1, 1, 2, 3, 5, 8 where n is provided by the user.

n = int(input("Enter the number of terms: "))

a, b = 0, 1
count = 0

print("Fibonacci sequence:")
while count < n:
    print(a, end=" ")
    # Update values: a becomes b, and b becomes the sum of both
    a, b = b, a + b
    count += 1
print()  # For a new line at the end


# 18. Write a program that loops through a string using a while loop and prints a new
#     version of the string with all the vowels removed.

text = input("Enter a string: ")
vowels = "aeiouAEIOU"
result = ""
index = 0

while index < len(text):
    if text[index] not in vowels:
        result += text[index]
    index += 1

print("String without vowels:", result)


# 19. Write a program that scans a string using a while loop index to count how many
    #   times the specific two-character substring hi appears.

text = input("Enter a string: ")
target = "hi"
count = 0
index = 0

while index < len(text) - 1:

    if text[index:index+2] == target:
        count += 1
       
    index += 1

print(f"The substring 'hi' appears {count} times.")


# 20. Write a program to find and print all numbers in the list that are multiples of 5.
#     numbers = [12, 25, 7, 30, 18, 40, 55, 9]

numbers = [12, 25, 7, 30, 18, 40, 55, 9]

print("Multiples of 5 in the list:")
for num in numbers:
    if num % 5 == 0:
        print(num) 

# 21. Write a program that processes a string character by character using a while loop,
# converting all lowercase letters to uppercase and vice versa.

text = input("Enter a string: ")
swapped_text = ""
index = 0

while index < len(text):
    char = text[index]
    if char.islower():
        swapped_text += char.upper()
    elif char.isupper():
        swapped_text += char.lower()
    else:
        swapped_text += char  # Keeps spaces/symbols as they are
    index += 1

print("Swapped case string:", swapped_text)

# 22. Answer: The inner loop j runs 2 times for every single increment of the outer loop i.

# 23. Answer: The mistake is that variable j is initialized outside of the outer loop (on line 2)
#     instead of being reset inside the outer loop.

# 24. Answer: The program will find and print 5.

# 25. Answer: No, -1 is not added to the total.
#     Final printed total: 11

# 26. Answer: Number of times "loop" prints: 0 (it does not print at all).
#     Final value of x: 10

# 27. Answer: x evaluates to False when its value becomes 0.

# 28. Answer: The Fibonacci sequence.

# 29. Write a Python function that accepts a string and counts the number of upper and 
#     lower case letters.

def count_case_characters(text):
    upper_count = 0
    lower_count = 0
    index = 0

    while index < len(text):
        char = text[index]
        if char.isupper():
            upper_count += 1
        elif char.islower():
            lower_count += 1
        index += 1
        
    print(f"No. of upper case characters : {upper_count}")
    print(f"No. of lower case characters : {lower_count}")

sample_string = 'Bato muni ko phool'
count_case_characters(sample_string)

# 30. Write a program that displays the following menu repeatedly until the user
# chooses to exit:
# 1. Add two numbers
# 2. Subtract two numbers
# 3. Multiply two numbers
# 4. Exit

while True:
    print("\n--- MENU ---")
    print("1. Add two numbers")
    print("2. Subtract two numbers")
    print("3. Multiply two numbers")
    print("4. Exit")
    
    choice = input("Enter your choice (1-4): ")
    
    if choice == '4':
        print("Exiting program. Goodbye!")
        break
    elif choice in ['1', '2', '3']:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        
        if choice == '1':
            print(f"Result: {num1 + num2}")
        elif choice == '2':
            print(f"Result: {num1 - num2}")
        elif choice == '3':
            print(f"Result: {num1 * num2}")
    else:
        print("Invalid choice! Please select a valid option.")

# 31. Write a program that repeatedly asks the user to enter numbers until they enter
# 0. Count how many positive and negative numbers were entered exclude 0.

pos_count = 0
neg_count = 0

while True:
    num = int(input("Enter a number (0 to stop): "))
    if num == 0:
        break
    elif num > 0:
        pos_count += 1
    else:
        neg_count += 1

print(f"Positive numbers: {pos_count}")
print(f"Negative numbers: {neg_count}")

# 32. Write a program that takes two numbers start and end and prints all prime
# numbers between them using while loops.

start = int(input("Enter start number: "))
end = int(input("Enter end number: "))

print(f"Prime numbers between {start} and {end}:")
current = start

while current <= end:
    if current > 1:
        is_prime = True
        divisor = 2
        
        while divisor * divisor <= current:
            if current % divisor == 0:
                is_prime = False
                break
            divisor += 1
        if is_prime:
            print(current, end=" ")
    current += 1
print()

# 33. Write a program to find the numbers which are below 20 in the list.
# numbers = [12, 40, 21, 31, 10, 7, 5]

numbers = [12, 40, 21, 31, 10, 7, 5]

print("Numbers below 20:")
for num in numbers:
    if num < 20:
        print(num, end=" ")
print()

# 34. Write a program to replace all numbers greater than 50 with 0 in the list and print
# the updated list.
# numbers = [45, 60, 12, 75, 30, 55, 8, 90]

numbers = [45, 60, 12, 75, 30, 55, 8, 90]
index = 0

while index < len(numbers):
    if numbers[index] > 50:
        numbers[index] = 0
    index += 1

print("Updated list:", numbers)

# 35. Write a program to count how many numbers are divisible by both 3 and 5 in the
# list.
# numbers = [15, 25, 30, 45, 60, 12, 90, 7]

numbers = [15, 25, 30, 45, 60, 12, 90, 7]
count = 0

for num in numbers:
    if num % 3 == 0 and num % 5 == 0:
        count += 1

print(f"Count of numbers divisible by both 3 and 5: {count}")

# 36. Write a program to check whether the list is in ascending order or not using a
# while loop. Print sorted or not sorted numbers = [10, 15, 25, 30, 45]

numbers = [15, 25, 30, 45, 60, 12, 90, 7]
count = 0

for num in numbers:
    if num % 3 == 0 and num % 5 == 0:
        count += 1

print(f"Count of numbers divisible by both 3 and 5: {count}")

# 37. Print alphabet series a to z.

current_char = 97

while current_char <= 122:
    print(chr(current_char), end=" ")
    current_char += 1
print()

# 38. Write a program that iterates through the list of chapter page counts [45, 30, 50,
# 40] and starting the count at 1 to print a message for each chapter in the format:
# Chapter [Number] has [Pages] pages

pages = [45, 30, 50, 40]
chapter_num = 1
index = 0

while index < len(pages):
    print(f"Chapter {chapter_num} has {pages[index]} pages")
    chapter_num += 1
    index += 1

# 39. You have two lists of numbers, and you need to find out which numbers appear
# in both lists.
# Given two lists of numbers [1,2,3,4,5] and [3,4,5,6,7]

list1 = [1, 2, 3, 4, 5]
list2 = [3, 4, 5, 6, 7]
common = []

for num in list1:
    if num in list2 and num not in common:
        common.append(num)

print("Numbers appearing in both lists:", common)

# 40. Print multiplication table of 2,4,6,7,8

targets = [2, 4, 6, 7, 8]

for num in targets:
    print(f"\nMultiplication Table of {num}:")
    i = 1
    while i <= 10:
        print(f"{num} x {i} = {num * i}")
        i += 1

# 41. Write a program to check whether the list contains any duplicate numbers or not
# using a while loop. If the list has any duplicate, print has Duplicates, otherwise
# print no duplicates.

numbers = [10, 15, 25, 30, 45]  # Modify this to test with duplicates (e.g., add another 15)
has_duplicates = False
i = 0

while i < len(numbers):
    j = i + 1
    while j < len(numbers):
        if numbers[i] == numbers[j]:
            has_duplicates = True
            break
        j += 1
    if has_duplicates:
        break
    i += 1

if has_duplicates:
    print("has Duplicates")
else:
    print("no duplicates")