def palindrome(str):  #def is a function and palindrome is a variable and str is a parameter
    res = ""    #res is a empty string and we consider as res=result
    for char in str: #it is a for loop char is a reference 
        if char.isalnum(): # if is the statement loop conditions 
            res += char.lower() # res=rse+char.lower()  (it is only lower cases)  the lower is the conver the uppercase to lower case 

    return res == res[::-1] # it is the return statement and [::-1 is a reverse]
text = input("Enter a string = ") # it is a input statements

if palindrome(text): # it is a  find the parlindrome or not we will check to use the if condition statement
    print("true")
else:  #else is the false condition statement
    print("false")
    

  