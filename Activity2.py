#create a class
class Employee:

    #initializing
    def __init__(self):
        print("Employee created")
    
    #creating destructor
    def __del__(self):
        print("Destructor called")

def Create_obj():
    print('Making object...')
    obj = Employee()
    print("Function end...")
    return obj

print("Calling Create_obj() function...")
obj = Create_obj()
print('program end')