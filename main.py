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
            
            stock_name_loop = True
            while stock_name_loop:
                stock_name = input("enter the name of share: ").lower().strip()
                if stock_name_loop == "":
                    stock_name_loop = False
                    
                    
            stock_ticker_loop = True
            while stock_ticker_loop: 
                stock_ticker = input("enter the ticker name of share: ").upper().strip()
                if stock_ticker_loop == "":
                    stock_ticker_loop = False
                    
                    
            buying_price_loop = True
            while buying_price_loop: 
                buying_price = int(input("enter the buying price: "))
                if buying_price < 0:
                    print("The buying price can never be negative")
                    buying_price_loop = False 
                elif buying_price == "":
                    buying_price_loop = False
                    
            number_of_shares_loop = True
            while number_of_shares_loop:
                number_of_shares = int(input("enter number of shares you are buying: "))
                if number_of_shares < 0:
                    print("The number of shares can never be less then 0")
                    number_of_shares_loop = False
                elif number_of_shares == "":
                    number_of_shares_loop = False
                    
                    
            asset = Asset(stock_ticker,stock_name,buying_price,number_of_shares)
            port.data_list(asset)
            port.load_from_disk()
    
      #that .ignore is working or not 
    
    
with open("data.json",'w') as dt:
    pass
    
main()


