import json
class all_searches:
    def get_total_value(self):
        pass
    
    def all_assets(self):
        with open("data.json","+r",encoding = "utf-8") as info:
            for i in info:
                print(i)
    
    def all_assets_name(self):
        with open("data.json",'r+',encoding = 'utf-8') as stock_names:
            data = json.load(stock_names)
            for i in data:
                print(i['stock_name'])
    
    def asset_with_date_time(self):
        with open("data.json",'+r',encoding='utf-8') as date_value:
            data = json.load(date_value)
            print(type(data))
            for i in data:
                print(i['date_time'])
                
    
    def total_value(self):
        with open("data.json",'r+',encoding = 'utf-8') as da:
            value = 0
            data = json.load(da)
            for i in data:
                print(f"Name of stock = {i['stock_name']} with price = {i['buy']}")
                value += i['buy']
            print(f"Total value of portfolio = {value}")
                
    
    def searcg_by_name(self,name):
        with open("data.json",'r+',encoding = 'utf-8') as fd:
            data = json.load(fd)
            for i in data:
                if name == i['stock_name']:
                    print(i)
        
    def search_by_date(self,date_):
        with open("data.json",'r+',encoding = 'utf-8') as da:
            data = json.load(da)
            for i in data:
                if date_ in i['date_time']:
                    print(i)
    













