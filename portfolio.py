import json
class Portfolio_class:
    def __init__(self):
        self.Asset = {}
        
        
    def buy_asset(self):
        pass
    
    def display_portfolio(self):
        pass
    
    def save_to_disk(self,data_object):
        print(data_object.shares)
        self.Asset['stock_name'] = data_object.shares
        self.Asset['stock_ticker'] = data_object.ticker
        self.Asset['buy'] = data_object.buy
        self.Asset['number of shares'] = data_object.number_of_shares
        print(self.Asset)
        with open("data.json","a",encoding = "utf-8") as add_asset:
                json.dump(self.Asset,add_asset)
        
            
    
    def load_from_disk(self):
        with open("data.json",encoding = "utf-8") as reader:
            print(reader.read())
    
#second branch comit