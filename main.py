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
        elif data not in ['stock','assets','search','quit']:
            process = True
        elif data == quit:
            process = False
        else: 
            process = False

    run = True

    while run:
        if data == "stock": 
            stock_entery()
            
            
            
def stock_namer():    
        while True:
            stock_name = input("enter the name of share: ").lower().strip()
            if stock_name == "":
                continue
            else:
                return stock_name        
            
def stock_ticker_fun():
        while True: 
            stock_ticker = input("enter the ticker name of share: ").upper().strip()
            if stock_ticker == "":
                continue
            else:
                return stock_ticker


def buying_price_fun():
        while True: 
            buying_price = input("enter the buying price: ").strip()
            if buying_price == "":
                continue
            try:
                number = float(buying_price)
                if number < 0:
                    print("The buying price can never be negative")
                else:
                    return number
            except ValueError:
                print("enter only number not the letters")
            else:
                return buying_price
            
            
def number_shares():
        while True:
            number_of_shares = input("enter number of shares you are buying: ")
            if number_of_shares  == "":
                print("The number of shares can never be less then 0")
                continue
            try:
                number = int(number_of_shares)
                if number < 0:
                    print("the number of shares can never be negative")
                else:
                    return number
            except ValueError:
                print("Enter the numbers only not any other letter")
            else:
                return number_of_shares

def stock_entery():
        port = Portfolio_class()
        stock_name = stock_namer()
        print(stock_name)
        
        stock_ticker = stock_ticker_fun()
        print(stock_ticker)
        
        buying_price = buying_price_fun()
        print(buying_price)
        
        number_of_shares = number_shares()
        print(number_of_shares)
        
        asset = Asset(stock_ticker,stock_name,buying_price,number_of_shares)
        port.data_list(asset)
        port.load_from_disk()
        
        
    

                

                
                

        
                
                

                    
                    
     
    
      #that .ignore is working or not 
    
    
with open("data.json",'w') as dt:
    pass
    
main()


