from dask.array import average
from dask.config import update

names = [
    ['Joe','kim'],
    ['Sam', 'Sue'],
    ['Kelly', 'Chris']
]

print(names[0][0])
print(names[0][1])
print(names[1][0])
print(names[1][1])
print(names[2][0])

#You're given a dictionary that stores the stock of items in a store:
#stock = {'apple': 50, 'banana': 20, 'orange': 35}
#Write a Python program that allows a user to update the stock of an item, add a new item, and delete an existing item. Include a brief explanation of your solution.

stock = {'apple': 50, 'banana': 20, 'orange': 35}

#update stock of an existing item
item_to_update = 'apple'
new_quantity = 70
stock[item_to_update] = new_quantity

#Add a new item
new_item = 'grape'
new_item_quantity = 60
stock[new_item] = new_item_quantity

#Delete an existing item
item_to_delete = 'orange'
del stock[item_to_delete]

#Display final stock
print("Updated Stock:", stock)


""" 3.3  Provide the Python code to demonstrate the following tasks:
a. Create a list of the numbers from 1 to 10.
b. Print the first three items in the list.
c. Print the last three items in the list.
d. Print the items from the 4th to the 7th in the list.
e. Print the list in reverse order. """

#a
numbers = [1,2,3,4,5,6,7,8,9,10]

#b
print(numbers[0], numbers[1], numbers[2])

#c
print(numbers[-3], numbers[-2], numbers[-1])

#d
print(numbers[3:7])

#e
numbers.reverse()
print(numbers)

"""3.5 Create a tuple named Grades containing the 
grades of a single student for 5 subjects: (90, 85, 77, 95, 88). 
Print the maximum and minimum grades from the tuple, 
and calculate and print the average grade for the student.  (10)
"""

#create tuple
Grades = (90, 85, 77, 95, 88)

#find the maximum grade
max_grades = max(Grades)
print(f"Maximum grade:", max_grades)

#find the minimum grade
min_grade = min(Grades)
print(f"Minimum grade:", min_grade)

#find the average
avg_of_student = sum(Grades) / len(Grades)
print(f"Average is:", avg_of_student)

"""
2.1Given the following list in Python:
initial_foods = ['pizza', 'sushi', 'tacos', 'pasta', 'burger']
Perform the following operations step-by-step and present your final code:
1.	Create a copy of the initial_foods list and store it in a new list called favorite_foods.
2.	Print the favorite_foods list.
3.	Check the length of the favorite_foods list and print the result.
4.	Add 'falafel' to the favorite_foods list.
5.	Remove 'tacos' from the favorite_foods list using the appropriate list method.
6.	Sort the favorite_foods list in alphabetical order and print the sorted list.
7.	Reverse the order of the favorite_foods list and print the reversed list.
8.	Using a for loop, iterate over the favorite_foods list and print each food item prefixed with "I love eating", e.g., "I love eating pizza."    (20 Marks)
"""

#1
initial_foods = ['pizza', 'sushi', 'tacos', 'pasta', 'burger']
favorite_list = initial_foods.copy()

#2
print(f"favorite foods: {favorite_list}")

#3
length = len(favorite_list)
print(length)

#4
favorite_list.append('falafel')
print(favorite_list)

#5
favorite_list.remove('tacos')
print(favorite_list)

#6
favorite_list.sort()
print(favorite_list)

#7
favorite_list.reverse()
print(favorite_list)

#8
for food in favorite_list:
    print(f"I love eating, {food}")

"""
1.1 In Python, tuples and lists are two types of data structures used to store collections of items. 
Describe the key differences between tuples and lists, 
focusing on their mutability and use cases. 
Provide a code example for each type, how they are declared and used in a Python program. [5]
"""

"""
1.2. Discuss the purpose of a set. 
Provide the Python code to return the number of elements within a set.[5]
"""

"""
1.3 What is the purpose of the append () and remove () methods in Python lists? 
Provide code examples to demonstrate their usage [5]
"""

"""
1.4 What is a dictionary in Python? 
How do you create and access elements in a dictionary? [5
"""

"""
Given the following dictionary in Python:

student_data = {
"name": "Goldberg",
"age": 19,
"grade": "B+"
              }   
Perform the following operations step-by-step and present your final code:
1. Check if the key "grade" exists in the student_data dictionary.
2. Print the value associated with the key "age" in the student_data dictionary.
3. Add a new key-value pair to the student_data dictionary, with the key "city" and the value "New York"
4. Print the updated student_data dictionary
"""

student_data = {'name': 'Goldberg', 'age': 19, 'grade': 'B+'}

#1
if 'grade' in student_data:
    print("grade exists")
else:
    print("the key grade does not exist")

#2
age = student_data.get('age')
print(age)

#3
student_data['city'] = 'New York'
#4
print(student_data)

"""
2.3 Write a program to unpack the following 
tuple into four variables and display each variable.  
Given: tuple1 = (10, 20, 30, 40)   [8 Marks]
"""

tuple1 = (10, 20, 30, 40)

a,b,c,d = tuple1
print(f"a = {a}")
print(f"b = {b}")
print(f"c = {c}")
print(f"d = {d}")

"""1.2. Explain what sets are in Python and 
describe at least three operations you can perform on sets (8 marks)
"""

inventory = {
    "Laptop": {
        "W_A": {'qty': 10, 'price': 999.999},
        "W_B": {'qty':5, 'price': 1099.99}
    },
    "Smartphone": {
        "W_A": {'qty':50, 'price': 599.99},
        "W_C": {'qty':40, 'price': 579.99}
    },
    "Tablet":{
        "W_B": {'qty': 25, 'price': 399.99},
        "W_C": {'qty':15, 'price': 389.99}
    }
}


























#stock = {'apple':'50', 'banana':20, 'orange': 35}
#if 'banana' in stock:
  #  print(stock['banana'])

#if 'grapes' not in stock:
  #  print('grapes are not in stock')

#Dictionaries are mutable objects - can add ket-value pairs
#stock['strawberry'] = 60
#stock['kiwi'] = 100
#print(stock)

#Deleting elements
#del stock['kiwi']
#print(stock)

#len function to get the number of functions
#num_items = len(stock)
#print(num_items)

