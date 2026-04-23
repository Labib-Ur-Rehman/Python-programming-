# ----------------------strongly type programming language----------------

# 1)  byte  ...>> 2^3= 8bit   ----------------------- the byte type in python is used to represent a sequence of bytes and it can hold values from 0 to 255 because it uses 8 bits to represent a single byte and each bit can have a value of either 0 or 1 so the total number of combinations for 8 bits is 2^8 which is equal to 256 but since the counting starts from 0 the maximum value that can be represented by a byte is 255 (0 to 255)
# 2)  short ...>> 2^15= 32768
# 3)  int   ...>> 2^31= 2147483648   -------------------- the int type in python 3 can handle all the integer values without any limit so there is no need for a separate long type in python 3 but in python 2 there was a long type which could handle larger integer values than the int type but in python 3 the int type can handle all the integer values without any limit so there is no need for a separate long type in python 3
# 4)  long  ...>> 2^63= 9223372036854775808 -----------------the long type didnt exsist in python 3 because the int type in python 3 can handle all the integer values without any limit so there is no need for a separate long type in python 3 but in python 2 there was a long type which could handle larger integer values than the int type but in python 3 the int type can handle all the integer values without any limit so there is no need for a separate long type in python 3
# 5)  float ...>> 2^32= 3.4e+38
# 6)  double...>> 2^64= 1.7e+308    --------------------------  python does not have these data types because python is a dynamically typed programming language which means that we do not need to specify the data type of a variable when we declare it and python will automatically assign the data type based on the value assigned to the variable


# ptyhon is dynamic programming language which means that we do not need to specify the data type of a variable when we declare it and python will automatically assign the data type based on the value assigned to the variable and also we can change the value of a variable to a different data type without any error because python is dynamically typed programming language    

institute_name = "        NEXTECH SKILL"  # in python space matter

print(
    institute_name
)  # it will print the string with spaces at the beginning because we have defined the string with spaces at the beginning and python will consider those spaces as part of the string and it will print them as well

print(
    institute_name.strip()
)  # it will print the string without spaces at the beginning because the .strip() function removes the leading and trailing spaces from the string and it will return a new string with the spaces removed but it does not change the original string so if we print the original string again it will still have the spaces at the beginning

print(
    institute_name.replace("SKILLS", "TECHNOLOGY").strip()
)  # it will replace the word "SKILLS" with "TECHNOLOGY" in the string and also remove the spaces at the beginning because we have used the .replace() function to replace the word and also used the .strip() function to remove the spaces at the beginning and it will return a new string with the desired changes but it does not change the original string so if we print the original string again it will still have the spaces at the beginning and also still have the word "SKILLS" instead of "TECHNOLOGY" because we have not changed the original string

find_word = "S"  # it will find the first occurrence of the letter "o" in the string and return the index of that occurrence which is 10 because the first occurrence of the letter "o" in the string is at index 10 (counting starts from 0) and if we want to find the second occurrence of the letter "o" in the string we can use the .find() function again but this time we will specify the starting index for the search as 11 (the index after the first occurrence) so it will find the second occurrence of the letter "o" in the string and return its index which is 17 because the second occurrence of the letter "o" in the string is at index 17 (counting starts from 0)
found = institute_name.find(find_word)  # it will


# ---------------------------------task-------------------------------------

random_word = input(
    "Enter a word :"
)  # it will get input from the user and store it in the variable random_word and the input function will return a string value so the type of random_word will be string

find_word = input(
    "Enter a letter to find in the word :"
)  # it will get input from the user and store it in the variable find_word and the input function will return a string value so the type of find_word will be string

replace_word = input(
    "Enter a letter to replace in the word :"
)  # it will get input from the user and store it in the variable replace_word and the input function will return a string value so the type of replace_word will be string

print(
    random_word.replace(find_word, replace_word)
)  # it will replace the first occurrence of the letter specified in find_word with the letter specified in replace_word in the string random_word and it will return a new string with the desired changes but it does not change the original string so if we print the original string again it will still have the original value without any changes because we have not changed the original string


# ----------------------------------------------------------------------



institute_name = "NEXTECH SKILL"  
find_word = "S"
found = institute_name.find(find_word ,2)  # it will find the first occurrence of the letter "S" in the string starting from index 2 and return the index of that occurrence which is 10 because the first occurrence of the letter "S" in the string is at index 10 (counting starts from 0) and if we want to find the second occurrence of the letter "S" in the string we can use the .find() function again but this time we will specify the starting index for the search as 11 (the index after the first occurrence) so it will find the second occurrence of the letter "S" in the string and return its index which is 17 because the second occurrence of the letter "S" in the string is at index 17 (counting starts from 0)  
print(found)
print(find_word.isalnum())  # it will check if the string find_word is alphanumeric or not and it will return True if the string is alphanumeric and False if the string is not alphanumeric because the .isalnum() function checks if all the characters in the string are alphanumeric (letters and numbers) and it returns True if all characters are alphanumeric and False if there is at least one character that is not alphanumeric (like space or special characters) in the string
print(find_word.isdigit())  # it will check if the string find_word is a digit or not and it will return True if the string is a digit and False if the string is not a digit because the .isdigit() function checks if all the characters in the string are digits (0-9) and it returns True if all characters are digits and False if there is at least one character that is not a digit (like letters or special characters) in the string
print(find_word.isnumeric())  # it will check if the string find_word is numeric or not and it will return True if the string is numeric and False if the string is not numeric because the .isnumeric() function checks if all the characters in the string are numeric (0-9) and it returns True if all characters are numeric and False if there is at least one character that is not numeric (like letters or special characters) in the string
print(find_word.isalpha())  # it will check if the string find_word is alphabetic or not and it will return True if the string is alphabetic and False if the string is not alphabetic because the .isalpha() function checks if all the characters in the string are alphabetic (letters) and it returns True if all characters are alphabetic and False if there is at least one character that is not alphabetic (like digits or special characters) in the string   










