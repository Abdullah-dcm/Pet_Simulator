#Question 1

#Write a function that takes in two parameters. Lets call them n and m and respectively.

#It uses an appropriate loop to take "n" numbers as inputs and multiplies each number with "m". The result should be printed.

#The function should return the sum of all multiplied numbers. Test your function by calling it with some value for n and m and outputting the return value.

def multiply_numbers(n, m):
  total_sum = 0  # This will store the sum of multiplied numbers

  for i in range(n):
      user_input = input(f"Enter number {i+1}: ")
      num = float(user_input)
      result = num * m
      print("Result after multiplying:", result)
      total_sum = result + 1
  return total_sum

# Example Test
sum_result = multiply_numbers(3, 5)
print("Sum of multiplied numbers:", sum_result)


"""
Question 2

Write a function named count_vowels() that takes a string as input and returns the
number of vowels (a, e, i, o, u) in the string.

The function should work regardless of upper/lowercase letters.

HINT: You can use len() to get total number of characters in a string and string[i]
to get character at ith index in the string.

Test your function with a sentence of your choice.
"""
def count_vowels(text):
  vowels = "aeiou"
  count = 0
  text = text.lower()  # so A and a are treated the same
  for char in text:
      if char in vowels:
          count = count + 1
  return count

# Example Test
sentence = "I Love Python Programming"
print("Number of vowels:", count_vowels(sentence))




"""
Question 3

Write a function named max_in_list() that accepts a list of numbers and returns
the largest number in the list.

You are not allowed to use the built-in max() function.

Test your function with a list like [4, 7, 1, 9, 2].
"""
def max_in_list(numbers):
  largest = numbers[0]
  for num in numbers:
      if num > largest:
          largest = num
  return largest

# Example Test
result = max_in_list([4, 7, 1, 9, 2])  
print("Largest number:", result)


"""
Write a function named is_valid_password() that takes a string as input and returns
True if:

- It is at least 8 characters long
- It contains at least one digit

Otherwise, return False.
"""

def is_valid_password(password):
  if len(password) < 8:
      return False