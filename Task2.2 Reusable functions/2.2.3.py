''' Use Default Parameters

Concepts Covered

   Optional arguments
   Default values

Example

    def greet(name="Guest"):
        print("Welcome", name)
    
    greet()
    greet("John")
    '''
def greet(name="Guest"):
    print("Welcome", name)  
greet()
greet("John")
greet("Alice")