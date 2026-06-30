import json
class Portfolio_class:
    def __init__(self):
        self.Asset = {}
        
        
        
    def buy_asset(self):
        pass
    
    def display_portfolio(self):
        pass
    
    
    # def indexer(self):
    #     with open("counter.txt","r",encoding = 'utf-8') as ct:
    #         count = int(ct.read())
    #     return count
            
    def save_to_file(self,st_info):
        with open("data.json","r+",encoding = "utf-8") as add_asset:
            try:
                # print(st_info)
                data = json.load(add_asset)
                print("fda")
                type(data)
            except json.JSONDecodeError as dc:
                print(dc)
                datas = []
                # datas.append(data)
                datas.append(st_info)
            #    print(datas)
            #    datas = st_info 
                # print(f"{datas} second time")   
                # add_asset.seek(0)   
            next_line = json.dumps(st_info)
            add_asset.write(next_line + '\n')
            # add_asset.truncate()
        
                
            
    def data_list(self,data_object):
        print(data_object.shares)
        self.Asset['stock_name'] = data_object.shares
        self.Asset['stock_ticker'] = data_object.ticker
        self.Asset['buy'] = data_object.buy
        self.Asset['number of shares'] = data_object.number_of_shares
        # print(self.Asset)
        self.save_to_file(self.Asset)
        
        
    
                
    def load_from_disk(self):
        with open("data.json",encoding = "utf-8") as reader:
            print(reader.read())
    
#second branch comit