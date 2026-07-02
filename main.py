import os
from asset import Asset 
from portfolio import Portfolio_class
import datetime
from sercher import all_searches as search

#second branch commit 

def main():
    while True:
        data = input(
            "\n --MAIN MENU-- \n"
            "type (STOCK) for new entery \n"
            "Type (ASSETS) for check the protfolio \n"
            "Type (SEARCH) for searching asset from portfolio: \n"
            "Type (QUIT) for stopping the program to run:\n "
            "type (restart) for restarting full app: "
            "ENTER YOUR CHOICE: \n").lower().strip()
        if data == "":
            print("\n Enter the command from (STOCK,ASSETS,SEARCH)\n")
            continue
        elif data not in ['stock','assets','search','quit']:
            continue
        elif data == quit:
            break
        else: 
            break

    run = True

    while run:
        if data == "stock": 
            stock_entery()
        if data == "assets":
            print_all_assets()
            break
        if data == "restart":
            main()
        if data == "quit":
            break
            
            
def date():
    dates = datetime.datetime.now()
    return str(dates)
    
            
def stock_namer():    
        while True:
            stock_name = input("enter the name of share: ").lower().strip()
            if stock_name == "":
                continue
            if stock_name == "quit":
                break
            if stock_name == "restart":
                main()
            else:
                return stock_name        
            
def stock_ticker_fun():
        while True: 
            stock_ticker = input("enter the ticker name of share: ").upper().strip()
            if stock_ticker == "":
                continue
            if stock_ticker == "restart":
                main()
            if stock_ticker == "quit":
                break
            else:
                return stock_ticker


def buying_price_fun():
        while True: 
            buying_price = input("enter the buying price: ").strip()
            if buying_price == "":
                continue
            if buying_price == "restart":
                main()
            if buying_price == "quit":
                break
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
            if number_of_shares == "restart":
                main()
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
        # print(stock_name)
        
        stock_ticker = stock_ticker_fun()
        # print(stock_ticker)
        
        buying_price = buying_price_fun()
        # print(buying_price)
        
        number_of_shares = number_shares()
        # print(number_of_shares)
        
        date_time = date()
        
        asset = Asset(stock_ticker,stock_name,buying_price,number_of_shares,date_time)
        port.data_list(asset)
        port.load_from_disk()
        
def print_all_assets():
    while True:
        asset_data = search()
        info = input("For full portfolio type (portfolio)\n"
                    "For date of assets type (DATE)\n"
                    "For all the assests name type (NAMES)\n"
                    "For the total value of all assets type (TOTAL)\n"
                    "if you want to restart app type (restart)").lower().strip()
        if info == "protfolio":
            asset_data.all_assets()
            continue
        if info == "date":
            asset_data.asset_with_date_time()
            continue
        if info == "names":
            asset_data.all_assets_name()
            continue
        if info == "total":
            asset_data.total_value()
            continue
        if info == "restart":
            main()
        if info == "quit":
            break
        
        asset_data.search_by_date("2026-07-02")
        
    
    def searching_perticular_asset():
        searching_asset = search()
        while True:
            into = input( "For searching by name type (name)"
                    "For search by date enter the dart like (date)\n").lower().strip()
            if into == "name":
                name = input("enter the name of stock").lower().strip()
                if name == "quit":
                    break
                searching_asset.searcg_by_name(name)
            if into == "date":
                datee = input("enter the date").strip()
                if datee == "quit":
                    break
                searching_asset.search_by_date(datee)  
            if into == "quit":
                break
            if into == "restart":
                main()
    

                

                
                

        
                
                

                    
                    
     
    
      #that .ignore is working or not 
    
    

    
main()


