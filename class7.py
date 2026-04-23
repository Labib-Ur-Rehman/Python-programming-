
# # whenever we make function in python we made it with defination "def" and then we give name to function and then we put parenthesis and then we put colon and then we put body of function in next line with indentation
# # list is in order from but dictionary is in unorder form and it is in key and value pair
# def days(val):                             # function name is days and it takes one parameter val which is the key of dictionary
#     ls={ 1:'monday',                    # dictionary is in curly brackets {} and it has key and value pair
#         2:'tuesday',
#         3:'wednesday',
#         4:'thursday',
#         5:'friday',
#         6:'saturday',
#         7:'sunday',
#         }
#     # return ls.get(1)     # it will return the value of key 1 which is monday
#     return ls.get(val,'no found')                              # it will return the value of key if key is not found it will return "no found"

# data = int(input("enter the day using number from 1 to 7: "))    # it will take input from user and store it in variable data
# final_day= days(data)    # it will call the function days and pass the value of data as argument and it will return the value of key which is entered by user and store it in variable final_day

# # print(days(data))                                            # it will call the function days and pass the value of data as argument and it will return the value of key which is entered by user     

# print(final_day)    # it will print the value of final_day which is the value of key which is entered by user     


# if (final_day.capitalize() == 'Monday' or final_day.capitalize() == 'Tuesday' or final_day.capitalize() == 'Wednesday' or final_day.capitalize() == 'Thursday' or final_day.capitalize() == 'Friday'):    #the .capitalize() method converts the first character of a string to uppercase and the rest to lowercase. it will check if final_day is equal to any of the weekday then it will print "it is a weekday" otherwise it will print "it is holiday"
#     print("it is a weekday")
# else:  
#     print("it is holiday")
    
    
# -----------------------------------------another way---------------------------------------------------------------
    
    
# def days(val):                             # function name is days and it takes one parameter val which is the key of dictionary
# days_switch ={ 1:'monday',                    # dictionary is in curly brackets {} and it has key and value pair
#         2:'tuesday',
#         3:'wednesday',
#         4:'thursday',
#         5:'friday',
#         6:'saturday',
#         7:'sunday',
#         }
   
#     # return ls.get(1)     # it will return the value of key 1 which is monday
# def days(val):
#     return days_switch.get(val,'no found')                              # it will return the value of key if key is not found it will return "no found"

# data = int(input("enter the day using number from 1 to 7: "))    # it will take input from user and store it in variable data
# final_day= days(data)    # it will call the function days and pass the value of data as argument and it will return the value of key which is entered by user and store it in variable final_day

# # print(days(data))                                            # it will call the function days and pass the value of data as argument and it will return the value of key which is entered by user     

# print(final_day)    # it will print the value of final_day which is the value of key which is entered by user     


# if (final_day.capitalize() == 'Monday' or final_day.capitalize() == 'Tuesday' or final_day.capitalize() == 'Wednesday' or final_day.capitalize() == 'Thursday' or final_day.capitalize() == 'Friday'):    #the .capitalize() method converts the first character of a string to uppercase and the rest to lowercase. it will check if final_day is equal to any of the weekday then it will print "it is a weekday" otherwise it will print "it is holiday"
#     print("it is a weekday")
# else:  
#     print("it is holiday")

#-------------------------------------------------LOOPS------------------------------------------------------------
#1 for loop                             we use for loop when we have limit of loop
#2 while loop                          we use while loop when we dont have limit of loop and 


#------------for loop --------

#(int i=0; i<10; i++)   in c++  for loop is like this but in python it is different
#in python for loop is like this


# for i in range(10):                                      # it will print 0 to 9 because range function starts from 0 and ends at n-1
#     print(i)

# for i in range(2,10):                                   # it will print 2 to 9 because range function starts from 2 and ends at n-1
#     print(i)



# for i in range(2,10,2):                                   # it will print 2 to 9 with step of 2 because range function starts from 2 and ends at n-1 and step is 2
#     print(i)
                                                             #the last 2 in range function is step which means it will print every 2nd number starting from 2 to 9 and 1 is default step if we dont mention it in range function

# name="labeeb"
# for i in range(10):
#  print(name[3])                                              # it is a for loop which will print the 4th character of the string "labeeb" 10 times because range function starts from 0 and ends at n-1 and it will print the character at index 3 which is "e" in the string "labeeb" 10 times


# name = "labib"                                                         
# for i in range(10):                                                 #it will cause error because the string "labib" has only 5 characters and range function starts from 0 and ends at n-1 so it will try to access index 5 which is out of range and it will cause error     
#     if (name[i] == 'b'):
#         print(name[i])                                              # it is a for loop which will print the character "b" in the string "labib" 10 times because range function starts from 0 and ends at n-1 and it will check if the character at index i is equal to "b" then it will print the character at index i which is "b" in the string "labib" 10 times

# name = "labib"
# for i in range(5):
#     if (name[i] == 'b'):
#         print(name[i])                                               # it is a for loop which will print the character "b" in the string "labib" 2 times because range function starts from 0 and ends at n-1 and it will check if the character at index i is equal to "b" then it will print the character at index i which is "b" in the string "labib" 2 times because there are 2 "b" in the string "labib"    



# name = "labib"
# for i in range(len(name)):                                               # it is a for loop which will print the character "b" in the string "labib" 2 times because range function starts from 0 and ends at n-1 and it will check if the character at index i is equal to "b" then it will print the character at index i which is "b" in the string "labib" 2 times because there are 2 "b" in the string "labib" and len function will return the length of the string which is 5 so it will print the character at index 0 to 4 which is "l", "a", "b", "i", "b" and it will check if the character at index i is equal to "b" then it will print the character at index i which is "b" in the string "labib" 2 times because there are 2 "b" in the string "labib"    
#     if (name[i] == 'b'):
#         print(name[i])  


# numbers =[2,4,6,8]

# for i in numbers:
#     print(i)                                              # it is a for loop which will print the numbers in the list "numbers" because it will iterate through the list "numbers" and print each element in the list "numbers" which are 2, 4, 6, 8        


# numbers=[1,2,3,4,5,6,7,8,9,10]
# for num in numbers:
#     if(num%2!=0):
#         print (num)                                              # it is a for loop which will print the even numbers in the list "numbers" because it will iterate through the list "numbers" and check if the number is even or not by using modulus operator and if the number is even then it will print the number in the list "numbers" which are 2, 4, 6, 8, 10
#                                           # it is a for loop which will print the numbers in the list "numbers" because it will iterate through the list "numbers" and print each element in the list "numbers" which are 1, 2, 3, 4, 5, 6, 7, 8, 9, 10


sentence = "this is a sentence whih need to printed without vovels"
vowel =['a','e','i','o','u']
for ch in sentence:
    if ch in vowel:
        continue    
    print(ch,end="")                                              # it is a for loop which will print the characters in the string "sentence" without vowels because it will iterate through the string "sentence" and check if the character is in the list "vowel" then it will skip the character and continue to the next character in the string "sentence" and if the character is not in the list "vowel" then it will print the character in the string "sentence" without vowels because we have used end="" in print function which will print the characters in the same line without space between them and it will print the characters in the string "sentence" without vowels which are "t", "h", "s", " ", "s", " ", "s", "n", "t", "n", "c", " ", "w", "h", "h", " ", "n", "d", " ", "t", " ", "p", "r", "n", "t", "d", " ", "w", "t", "h", "o", "u", "t",(" ", "v",("l",("s"      






