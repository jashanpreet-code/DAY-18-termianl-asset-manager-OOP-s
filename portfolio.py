import json
class Portfolio_class:
    def __init__(self):
        self.Asset = {}
        

    
    def writing_file(self,ad):
        with open("data.json",'w',encoding='utf-8') as writer:
            json.dump(ad,writer,indent = 4)       
            
            
    def save_to_file(self,st_info):
        with open("data.json","r+",encoding = "utf-8") as add_asset:
            try:
                # print(st_info)
                data = json.load(add_asset)
                print("fda")
                type(data)
            except json.JSONDecodeError as dc:
                print(dc)
                data = []
            data.append(st_info) 
            self.writing_file(data)
            # next_line = json.dumps(data)
            # add_asset.write(next_line +'\n')
            # add_asset.truncate()
    
    
                
            
    def data_list(self,data_object):
        print(data_object.shares)
        self.Asset['stock_name'] = data_object.shares
        self.Asset['stock_ticker'] = data_object.ticker
        self.Asset['buy'] = data_object.buy
        self.Asset['number of shares'] = data_object.number_of_shares
        self.Asset['date_time'] = data_object.date_time
        # print(self.Asset)
        self.save_to_file(self.Asset)
        
         
    def load_from_disk(self):
        with open("data.json",encoding = "utf-8") as reader:
            print(reader.read())
    
