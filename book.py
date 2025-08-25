class Book:
    def __init__(self,title,author,price):
         self.title=title
         self.author=author
         self.price=price
    def display(self): 
        print(f"Book:{self.title}\n")
        print(f"Author: {self.author}\n")
        print(f"Price: {self.price}\n")
    def update(self,new_price): 
        self.price=new_price

b1=Book("Suiseikh","Annsii","250")
b1.display()
b1.update(400)
b1.display()
