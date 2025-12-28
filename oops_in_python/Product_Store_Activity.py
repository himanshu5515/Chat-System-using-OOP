# Design and create an online store for Products(name,price).
# Track total products being created.
# Create a static method to calculate discount on each product based on a5 parameter

class Store:
    count_product=0

    def __init__(self,name,price):
        self.name=name
        self.price=price
        Store.count_product+=1

    @classmethod
    def get_count(cls):
        print(f"total product in store = {cls.count_product}")
    
    
    def get_info(self):  # instance menthod
        print(f"price of {self.name} is Rs.{self.price}")


    @staticmethod
    def dicount_apply(price,discount):
        print(f"After apply discount price = {price-(price*discount/100)}")
    
p1=Store("phone",10_000)
p2=Store("laptop",50_000)
p3=Store("Ipad",15_000)

# p1.get_info()
# p3.get_info()
Store.get_count()
p1.dicount_apply(10_000,10)
