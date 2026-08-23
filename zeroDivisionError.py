import sys

try:
    # a = 10
    # b = 0
    # result = a/b
    lst = [10, 20]
    print(lst[2])
except ZeroDivisionError:
    print("Cannot divide by zero")
# except IndexError:
#     print("Index out of bound")
except Exception as e:
    print(e)
    # raise
    sys.exit()
finally:
    print("executing finally") 

print("outside try")


