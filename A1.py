#class creation
class Myclass:

    #private variale
    __privateVar = 27;

    #private method
    def __privMeth(self):
        print("I'm inside class myclass")

    #function to print value private variable
    def hello(self):
        print("Private variable value: ",Myclass.__privateVar)

#object creation and method call
foo = Myclass()
foo.hello()
foo.privMeth