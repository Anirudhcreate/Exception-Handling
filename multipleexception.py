try:
    n1=int(input("Enter a number: "))
    n2=int(input("Enter a number: "))
    r=n1/n2
    print("The result is " , r)
except ZeroDivisionError:
    print("Division with zero is not allowed")
except ValueError:
    print("An incorrect value has been entered")
except NameError:
    print("Variable has not been defined")
except:
    print("Some error occured")
finally:
    print("I will execute no matter what.")