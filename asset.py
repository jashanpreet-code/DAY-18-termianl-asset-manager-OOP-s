class Asset:
    def __init__(self,ticker,shares,buy,number_of_shares,date_time):
        self.ticker = ticker
        self.shares = shares
        self.buy = buy
        self.number_of_shares = number_of_shares
        self.date_time = date_time
        
    # def get_total_value(self):
    #     pass
    
    # def all_assets(self):
    #     with open("data.json",'+r',encoding = "utf-8") as assets:
    #         print(assets.read()) 
    
#checking the second branch commit