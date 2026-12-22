#--------------------------calulator---------------------------------------

user_name = input("Enter your name: ")
again= "yes"
while again == "yes".lower():
    print("\n --------NEW CALCULATION--------") 
    num1 = int(input("Enter the first number: "))
    op = input("Enter the operator: ")
    num2 = int(input("Enter the second number: "))
    if num2 == 0 and (op == "/"or op =="//" or op == "%"):
        print("wrong operation , please try agin")
    elif op == "+":
        print(f"The result ms {user_name} is : {num1 + num2}")
    elif op == "-" :
        print(f"the result ms {user_name} is : {num1 - num2}")
    elif op == "*" :
        print(f"the result ms {user_name} is : {num1 * num2}")
    elif op == "**" :
        print(f"the result ms {user_name} is : {num1 ** num2}")
    elif op == "//" :
        print(f"the result ms {user_name} is : {num1 // num2}")
    elif op == "/" :
        print(f"the result ms {user_name} is : {num1 / num2}")
    elif op == "%" :
        print(f"the result ms {user_name} is : {num1 % num2}")
    else :
        print(f"Invalid operator ms {user_name}. Please use one of the following: +, -, *, /, **, //, %.")

    again= input("\n Do you Want to calculate again ? (Yes/No)").lower()