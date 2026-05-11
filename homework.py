# User 1 Information
name1 = input("Enter the name of the first user: ")
age1 = int(input("Enter the age of the first user: "))
height1 = float(input("Enter the height of the first user (in cm): "))

# User 2 Information
name2 = input("Enter the name of the second user: ")
age2 = int(input("Enter the age of the second user: "))
height2 = float(input("Enter the height of the second user (in cm): "))

# Displaying sentences
print(f"\nUser 1: {name1} is {age1} years old and is {height1} cm tall.")
print(f"User 2: {name2} is {age2} years old and is {height2} cm tall.")

# Calculate total height
total_height = height1 + height2
print(f"\nThe total combined height of both users is {total_height} cm.")

