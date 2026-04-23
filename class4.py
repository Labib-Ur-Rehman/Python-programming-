# #................................................boolean...........................................................
# #boolean is a datatype
# is_attended = True

# print(is_attended)    #-------->> the output will be true because we have assigned the value true to the variable is_attended



# is_attended = False

# print(is_attended)    #-------->> the output will be false because we have assigned the value false to the variable is_attended


# print(bool(0))    #-------->> the output will be false because 0 is considered as false in boolean context

# print(bool(1))    #-------->> the output will be true because 1 is considered as true in boolean context

# print(bool(2))    #-------->> the output will be true because any non-zero number is considered as true in boolean context

# print(bool(-1))    #-------->> the output will be true because any non-zero number is considered as true in boolean context

# print(bool(0.0))    #-------->> the output will be false because 0.0 is considered as false in boolean context

# print(bool(0.1))    #-------->> the output will be true because any non-zero number is considered as true in boolean context

# print(bool(""))    #-------->> the output will be false because empty string is considered as false in boolean context

# print(bool("0"))    #-------->> the output will be true because non-empty string is considered as true in boolean context

# print(bool("hello"))    #-------->> the output will be true because non-empty string is considered as true in boolean context



#-----------------------------------------------------------logics and operators--------------------------------------------------------------------------



# age= 19
# if (age >= 18):
#     print(f"your age is {age} and you are eligible for licence")    #-------->> the output will be "your age is 19 and you are eligible for licence" because the condition is true

# else:
#  print(f"you are not eligible for licence your age is {age} which is less than 18")    #-------->> the output will be "you are not eligible for licence your age is 19 which is less than 18" because the condition is false

#--------------------------------------------------------------------------------------------

age = input('enter your age')

# if (age >= 18):    #it will not run correctly because  in input age is string but we r comparing it with int 

if (age >='18'):    # it will run correctly because we are comparing string with string and in string comparison '1' is greater than '0' so it will return true and the output will be "your age is 19 and you are eligible for licence" because the condition is true
    
    print(f"your age is {age} and you are eligible for licence")    #-------->> the output will be "your age is 19 and you are eligible for licence" because the condition is true

else:
 print(f"you are not eligible for licence your age is {age} which is less than 18")    #-------->> the output will be "you are not eligible for licence your age is 19 which is less than 18" because the condition is false



if(age>=18):
    print(f"your age is {age} and you are eligible for licence")    #-------->> the output will be "your age is 19 and you are eligible for licence" because the condition is true
else:
    print(f'not eligible for licence your age is {age} which is less than 18')    #-------->> the output will be "you are not eligible for licence your age is 19 which is less than 18" because the condition is false

if(age>50):
    print(f"your age is {age} and you are a senior citizen")    #-------->> the output will be "your age is 51 and you are a senior citizen" because the condition is true  



#---------------------------------------------------------------------------------------------------------------------------------------------------------------

if(age>=18 and age<=60):
    print(f"your age is {age} and you are eligible for licence")    #-------->> the output will be "your age is 19 and you are eligible for licence" because the condition is true
elif(age>=50):
    print(f'not eligible for licence your age is {age} which is less than 18')    #-------->> the output will be "you are not eligible for licence your age is 19 which is less than 18" because the condition is false

if(age>50):
    print(f"your age is {age} and you are a senior citizen")  


