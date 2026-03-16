class Employee:
    def __init__(self, name, id):
        print("Employee created")

    def __del__(self):
        print("destructer called")

def Create_obj():
    print("Creating object")
    obj = Employee()
    return obj

print("Calling function")
obj = Create_obj()
print("Program Ended")