class Bank:
    def __init__(self,b):
        self.b=b
    def deposit(self,a):
        self.b+=a
x=Bank(100)
x.deposit(50)
print(x.b)
