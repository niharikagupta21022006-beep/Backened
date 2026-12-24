
# try:
#     a = int(input("Enter first number:"))
#     b = int(input("Enter second number:"))

    
#     result = a/b
    

# except ZeroDivisionError:
#     print("Cannot divide by zero")


# except ValueError:
#     print("Invalid input")

# else:
#     print(result)

# finally:
#     print("Execution completed")

# class BankAccount:
#     def deposit(self,amount):


#         if amount <=0:
#             raise ValueError("Deposit amount must be greater than zero") 

file = open("data.txt","w")
file.write("Hello Backened Development")
file.close()

with open("data.txt","r") as file:
    content = file.read()
    print(content)