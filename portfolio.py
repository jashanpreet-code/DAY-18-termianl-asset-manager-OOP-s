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
        try:
            with open("data.json","w") as add_asset:
                add_asset.write(Asset)
    
    def load_from_disk(self):
        pass
    
#second branch comit