# creating a calculator using functions,loops,if-elif-else conditions
def addition(numbers):
    return sum(numbers) #here "sum" is built in function
def substract(numbers):
    result=numbers[0]
    for num in numbers[1:]:
        result-=num
    return result
def multiplication(numbers):
    result=1
    for num in numbers:
        result*=num
    return result
def division(numbers):
    result=numbers[0]
    for num in numbers[1:]:
        if num==0:
            return "Error:division by zero is not possible"
        else:
            result/=num
    return result
# to avoid the alphabets or words expect numbers
# allow negative values 
def is_number(value):
    value=value.strip()
    if value.startswith("-"):
        value=value[1:]
    return value.replace(".","",1).isdigit()
def get_numbers():
    while True:
        number=input("enter a numbers separt with space:").split()
        if all(is_number(num) for num in number):
            return [float(num) for num in number]
        else:
            print("invalid input, use numbers only")
def calculator():
    while True:
        print("welcome to calculator")
        print("1.addtion")
        print("2.substraction")
        print("3.multiplication")
        print("4.division")
        print("5.Exist")
        nums=get_numbers()
        choice=input("Enter  your choice from 1 to 5:")
        if choice == "5":
            print("your exist from the calculator")
            break
        elif choice in ["1","2","3","4"]:
            if choice == "1":
                print("addition is:",addition(nums))
            elif choice == "2":
                print("substraction is:", substract(nums))
            elif choice == "3":
                print("multiplication is:", multiplication(nums))
            elif choice == "4":
                print("division is:", division(nums))
        else:
            print("invalid input,please choose correct operator")
        print()     
calculator()
