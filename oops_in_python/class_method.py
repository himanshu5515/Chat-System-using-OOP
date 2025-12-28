class laptop:
    storagetype="SSD"
    ram="4gb"

    @classmethod #now it convert this into class method
    def get_storagetype(cls):
         print(f"stroage type is ={cls.storagetype} and {cls.ram}")


laptop.get_storagetype()