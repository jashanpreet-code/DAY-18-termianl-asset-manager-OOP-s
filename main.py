import os
from asset import Asset 
from portfolio import Portfolio_class

#second branch commit 

def main():
    process = True
    while process:
        data = input(
            "\n --MAIN MENU-- \n"
            "type (STOCK) for new entery \n"
            "Type (ASSETS) for check the protfolio \n"
            "Type (SEARCH) for searching asset from portfolio: \n"
            "Type (QUIT) for stopping the program to run:\n "
            "ENTER YOUR CHOICE: ").lower().strip()
        if data == "":
            print("\n Enter the command from (STOCK,ASSETS,SEARCH)\n")
            process = True
        elif data == quit:
            process = False
        else: 
            process = False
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
    
main()


