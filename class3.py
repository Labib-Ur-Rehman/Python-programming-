# salary =input ("enter your salary: ")


# print(f'data type is {type(salary)}')

# print(f'the number{salary}is  a {type(salary)}type')                    #this will show the type of data we are getting from user input it is always string type
# add_bonus =0.1
# bonus = 0.1*salary
# total_salary = bonus + salary
# print(f'total salary is {total_salary}')     #this will give us error because we are trying to add string and int type data

#------------------------------------- so we will type cast it into int -------------------- 

# salary =int(input ("enter your salary: "))
# print(f'the number{salary}is  a {type(salary)}type')                #this will show the type of data we are getting from user input it is always string type     
# add_bonus =0.1
# bonus = 0.1*salary
# total_salary = bonus + salary
# print(f'total salary is {total_salary}')     #this will give us the total salary after adding bonus to it because we have type casted the salary into int type so we can do mathematical operation on it


# ----------------------------split function----------- and functions------------------

# v1=input("enter first value:")   #get input from user
# v2=input("enter second value:")  #get input from user
# v3=input("enter third value:")   #get input from user
# total_val =sum(v1,v2,v3)   #sum is a built in function which will take a list of numbers and return the sum of those numbers but we have to type cast the input into int type because input is always string type

eng,urdu,islimyat= input("enter your marks in english,urdu,islimyat:").split(",")   #we can also use split function to get multiple inputs from user in one line and we have to specify the separator which is comma in this case
                                                                                                        # split is strring function which will split the input string into a list of strings based on the separator we have specified and we can assign the values to multiple variables at once as shown above 
                                                                
total_marks =eng+urdu+islimyat                                  
# print(total_marks)                             #it will concatinate     
                                                         
print(int(eng)+int(urdu)+int(islimyat))     #it will give us the total marks after type casting the input into int type so we can do mathematical operation on it                                                         
                                                                                                 
                                                                                                        
                                                                                                        