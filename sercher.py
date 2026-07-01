import json
class all_searches:
    def get_total_value(self):
        pass
    
    def all_assets(self):
        with open("data.json","+r",encoding = "utf-8") as info:
            print(info.read())
        
    
    def asset_with_date_time(self):
        with open("data.json",'+r',encoding='utf-8') as date_value:
            data = json.load(date_value)
            print(type(data))
                
            # for i in data:
            #     print(i['date_time'])
    
    
    
        
    
    













