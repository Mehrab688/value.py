'''
users={
    'Mehrab':"12345",
    'Musth':"1246"

}
try:
    username=input("Enter Username:").lower()
    #keyerror
    if username not in users:
        raise KeyError("User doesnt exists")
    password=input("Enter pasword:")
    if password !=users[username]:
        raise ValueError("Wrong password")
    print(f"Welcome {username},login Successful")

except KeyError as e:
    print("Error type is :",e)


except ValueError as e:
    print("Error type is :",e)


except Exception  as e:
    print("Unexpected Error type is :",e)


try:
    num1 = int(input("Number1: "))
    num2 = int(input("Number2: "))
    result = num1/num2
except ValueError:
    print("pls enter numerical value")
except ZeroDivisionError:
    print("Division by zero is not allowed")
except NameError as ex:
    print('the exception is' ,ex)
except:
    print("Some error occurred")
finally:
    print("I will execute no matter what happens")

'''
valid = False
while not valid:
    try:
        n=int(input("Enter a number"))
        while n%2 == 0:
            print("bye")
            valid= True

    except ValueError:
        print("Invalid")





