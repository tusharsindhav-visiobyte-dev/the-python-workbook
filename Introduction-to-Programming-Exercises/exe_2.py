# Exercise 2: Hello
# (9 Lines)
# Write a program that asks the user to enter his or her name. The program should
# respond with a message that says hello to the user, using his or her name.

name = input("Enter Your name: ")

# Using fstring
print(f"Hello, {name}")

# normal print 
print("Hello,",name) 

#  Using string concatenation
greetings = "Hello" + ", " + name
print(greetings)
