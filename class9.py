#---------------------inline "if"------------------------------------


# age = 17
# is_eligible = True if age  >=17 else False
# print(is_eligible)
# ---------------------------------------------  
# age = 17
# is_eligible = "you are eligible" if age  >=17 else False
# print(is_eligible)

# =------------------------------------------------

    # age = 17
    # is_eligible = "you are eligible" if age  >=17 else 0
    # print(is_eligible)
# ------------------------------------------------
# age = 17
# is_eligible = "you are eligible" if age  >=17 else "you are not eligible"
# print(is_eligible)

# ------------------------------------------------------inline ---for loop ------------------------------


# for i in range(100):
#     print(i)

# msking list of 10numbers using for loop 

# number = [i for i in range(10)]
# print(number)
# ---------------------------------------------------------------
# number=["1","2","3","4","5","6","7","8","9","10"]

# number_string= "-".join(number)  # it will join the numbers in the list "number" with a hyphen "-" in between each number and it will return a string with the numbers joined by the hyphen "-" because the .join() function takes an iterable (like a list) and joins its elements into a single string with the specified separator (in this case, a hyphen "-") between each element and it will return the resulting string
# print(number_string)

# -------------------------------------------------------------------

# number=[i for i in range(10)]

# number_string = "".join(str(number))

# print(number_string)

# # task ===================>>  change the datatype of list in string 

# number= [str(i)for i in range(10)]

# number_string = ",".join(number)

# print(number_string)


# -_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_

# number="11"
# number.append(number)
# print(number)  # it will cause error because the string "number" is immutable which means that we cannot change the value of a string once it is created and the .append() function is used to add an element to the end of a list but since "number" is a string and not a list it will cause error because we cannot use the .append() function on a string because it is immutable and it does not have the .append() function defined for it so it will cause error when we try to use the .append() function on a string   

#________________________________________________________________________________________________________--

names=["ali","ahmad","rahsid","hassan","hussain"]

new_names=[]

for name in names:
    new_names.append(name.upper())  # it will iterate through the list "names" and convert each name to uppercase using the .upper() function and then append the uppercase name to the list "new_names" using the .append() function and it will return a new list "new_names" with all the names in uppercase because the .upper() function converts all the characters in a string to uppercase and it returns a new string with the characters converted to uppercase but it does not change the original string so if we print the original list "names" again it will still have the original names in lowercase because we have not changed the original list "names"    
print(new_names)
