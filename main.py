import os
from asset import Asset 
from portfolio import Portfolio_class

#second branch commit 

data = input("FOR ENTERING NEW STOCK (STOCK) \n"
    "FOR CHECKING PORTFFOLIO (ASSETS)\n"
    "AND FOR SEARCHING PERTIQUALER STOCK WRITE ITS NAME:' ").lower()

port = Portfolio_class()
run = True

while run:
    if data == "stock":
        stock_name = input("enter the name of share: ")
        stock_ticker = input("enter the ticker name of share: ")
        buying_price = input("enter the buying price: ")
        number_of_shares = input("enter number of shares you are buying: ")
        asset = Asset(stock_ticker,stock_name,buying_price,number_of_shares)
        port.data_list(asset)
        port.load_from_disk()
    
      #that .ignore is working or not 
    
    
with open("data.json",'w') as dt:
    pass
    
    


