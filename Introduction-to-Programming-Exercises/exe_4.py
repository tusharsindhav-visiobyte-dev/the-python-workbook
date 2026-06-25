# Exercise 4: Area of a Field
# (Solved—15 Lines)
# Create a program that reads the length and width of a farmer’s field from the user in
# feet. Display the area of the field in acres.
# Hint: There are 43,560 square feet in an acre.

SQUARE_IN_ACRE = 43560

height, width = map(float, (input("Enter height and width of field seperated by space in feets: ").split()))

arce = (height * width) / SQUARE_IN_ACRE

print(f'The area of the field is',arce,'acres')