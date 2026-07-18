a = int(input("Enter Number A: "))
b = int(input("Enter Number B: "))
operation = int(input("Enter a opeartion to perform 1.Addition 2.Sub 3.Multiplication 4.Division"))

if(operation == 1):
    print("performing addtion: ", a+b)
elif(operation == 2):
    print("performing Sub: ", a-b)
elif(operation == 3):
    print("performing Multiplication", a*b)
elif(operation == 4):
    print("performing Division", a/b)
else:
    print("Invalid operation")