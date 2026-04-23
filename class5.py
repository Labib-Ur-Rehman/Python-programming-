    
    # -------------------------------------------functions---------------------------------------------------------
    
name = "nexTech Skill"
print(name.upper())                 #whenever we write function always type brackets ()  .upper() is a function
print(name.lower())                 # .lower() is a function it will write all letters in small
print(name.capitalize())            # .capitalize() is a function it will wwritefirst letter in capital and rest in small
print(name.title())                 # .title() is a function it will write first letter of each word in capital and rest in small
print(name.swapcase())              # .swapcase() is a function it will swap the case of each letter in the string
name.upper()                         # it will not change the original string because strings are immutable in python and all the above functions return a new string with the desired changes but they do not change the original string


name= name.upper()                         # it will change the original string because we are assigning the new string returned by the .upper() function to the variable name
print(name)                        # the output will be "NEXTECH SKILL" because we have changed the original string and all the above functions return a new string with the desired changes but they do not change the original string
    
    
    
    # -------------------------------------------List in python---------------------------------------------------------
    
    
names =["ali","hassan","zeeshan","sufiyan","abdullah"]    # list is a collection of items which is ordered and changeable and allows duplicate members

print(names)                                               # it will print the list of names   

                                                           # we can also access the list items by referring to the index number and index starts from 0 in python
print(names[0])                                            # it will print the first item in the list which is "ali"
print(names[1])                                            # it will print the second item in the list which is "hassan"
print(names[2])                                            # it will print the third item in the list which is "zeeshan"
print(names[3])                                            # it will print the fourth item in the list which is " 
print(names[4])                                            # it will print the fifth item in the list which is "abdullah"   


new_name="".join(names)    # it will join all the items in the list into a single string with no separator between them because we have specified an empty string as the separator in the join function 
print(new_name)            # it will print the joined string
    
new_name2=",".join(names)    # it will join all the items in the list into a single string with a comma separator between them because we have specified a comma as the separator in the join function
print(new_name2)            # it will print the joined string with comma separator between the names 


   
new_name3="".join(names).upper()  # it will join all the items in the list into a single string with no separator between them and also convert all the letters to upper case because we have specified an empty string as the separator in the join function and also used the .upper() function to convert all the letters to upper case
print(new_name3)            # it will print the joined string with all letters in upper case
    
    
print(type(new_name3))    # it will show the type of new_name3 which is string because the join function returns a string and the .upper() function also returns a string so the final output will be string type   
    
print(new_name[1:3])  # it will print the characters from index 1 to index 2 because the end index is exclusive in python slicing and it will print "li" because it will print the characters at index 1 and index 2 which are "l" and "i" respectively 
    
print(new_name[1:])   # it will print the characters from index 1 to the end of the string because we have not specified the end index in the slicing and it will print "lihassanzeeshansufiyanabdullah" because it will print all the characters from index 1 to the end of the string which are "l", "i", "h", "a", "s", "s", "a", "n", "z", "e", "e", "s", "h", "a", "n", "s", "u", "f", "i", "y", "a", "n", "a", "b", "d", "u", "l", "l", "a", "h" respectively 

print(len(new_name))    # it will show the length of the new_name string which is 29 because the join function has joined all the items in the list into a single string and the length of that string is 29 characters including spaces and commas if any

print(names[2:6])     # it will print the items from index 2 to index 5 because the end index is exclusive in python slicing and it will print ['zeeshan', 'sufiyan', 'abdullah'] because it will print the items at index 2, 3, 4 and 5 which are 'zeeshan', 'sufiyan', 'abdullah' respectively       

print(names [1:])    # it will print the items from index 1 to the end of the list because we have not specified the end index in the slicing and it will print ['hassan', 'zeeshan', 'sufiyan', 'abdullah'] because it will print all the items from index 1 to the end of the list which are 'hassan', 'zeeshan', 'sufiyan', 'abdullah' respectively  

print(type(names))    # it will show the type of names which is list because we have defined names as a list and the slicing operation also returns a list so the final output will be list type    

    
    
    
    
    
    
    
    
    
    
    
    
    
    