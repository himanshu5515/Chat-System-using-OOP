class laptop:

    @staticmethod
    def calc_discout(price,discount):
        finalprice=price-(discount * price/100)
        print(f"discounted prince= {finalprice}")

laptop.calc_discout(40_000,10)