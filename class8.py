# Program to calculate total and average marks of 5 subjects

# Taking input marks from user
english = float(input("Enter marks of English: "))
islamiat = float(input("Enter marks of Islamiat: "))
urdu = float(input("Enter marks of Urdu: "))
computer = float(input("Enter marks of Computer: "))
mathematics = float(input("Enter marks of Mathematics: "))

# Calculating total marks
total = english + islamiat + urdu + computer + mathematics

# Calculating average marks
average = total / 5

# Displaying results
print("\n----- Result -----")
print("Total Marks Obtained:", total)
print("Average Marks:", average)