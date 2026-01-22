from datetime import datetime
import time   
from plyer import notification
import csv
from requests import Session
from openpyxl import Workbook
import re
import json
import os
import sys  
from tabulate import tabulate
import logging


logging.basicConfig(filename="automation.log", level=logging.INFO, format="%(asctime)s | %(levelname)s | %(message)s")


class Color:
    GREEN = "\033[92m"
    CYAN = "\033[96m"
    YELLOW = "\033[93m"
    RED = "\033[91m"
    RESET = "\033[0m"
    BOLD = "\033[1m"




def main():
    x = 0

now = datetime.now()
weekly_xlsx = str(now.date()) + "weekly.xlsx"
monthly_xlsx = str(now.date()) + "monthly.xlsx"

class Sales:
    import os
    from tabulate import tabulate
    def __init__(self, serial, date, time, customer, address, phone, name, quantity, price, discount, total):
        self.serial = serial
        self.date = date
        self.time = time
        self.customer = customer
        self.address = address
        self.phone = phone
        self.name = name
        self.quantity = quantity
        self.price = price
        self.discount = discount
        self.total = total



    def __str__(self):
        return f"{self.seria},  {self.date}, {self.time}, {self.customer}, {self.address}, {self.phone}, {self.name}, {self.quantity}, {self.price}, {self.discount}, {self.total}"

    @property
    def address(self):
        return self._address

    @address.setter
    def address(self, address):
        if not address:
            pass
        self._address = address

    @property
    def phone(self):
        return self._phone

    @phone.setter
    def phone(self, phone):
        if not phone:
            pass
        self._phone = phone

    @property
    def name():
        return self._name

    @name.setter
    def name(self, name):
        if not name:
            pass
        self._name = name

    @property
    def quantity(self):
        return self._quantity

    @quantity.setter
    def quantity(self, quantity):
        if not quantity:
            pass
        self._quantity = quantity


    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, price):
        if not price:
            pass
        self._price = price

    @property
    def discount(self):
        return self._discount

    @discount.setter
    def discount(self, discount):
        if not discount:
            pass
        self._discount = discount

    @property
    def total(self):
        return self._total

    @total.setter
    def total(self, total):
        if not total:
            pass
        self._total = total

    @property
    def customer(self):
        return self._customer

    @customer.setter
    def customer(self, customer):
        if not customer:
            pass
        self._customer = customer



    @classmethod
    def sales_transaction(cls):
        #calculate totals
        #discount       
        #taxes automatically    
        #generate receipt (print/email) 
        # STEP 1: Using a while loop prompt user for product code

        while True:
            try:

                #while true get the product code
                snack = input(f"\n\n{Color.BOLD}{Color.GREEN}SNACKS⬇️\n\n1. Egg Roll\n2. Meat Pie\n3. Bons\n4. Fish Pie\n5. Ham Burger\n6. Small Chops\n\nSnacks:{Color.RESET} ").strip().title()
                price = input("Price #: ")
                qty = input("Quantity: ")
                if snack == "" or price == "" or qty == "":
                    break

                elif snack:
                    # STEP 2: Print out product information
                    quantity = int(qty)
                    unit_price = float(price)   
                    print(f"\n{snack} {qty} #{unit_price} #{unit_price * quantity}\n")



            except Exception as f:
                logging.error(f"❌️ERROR: {f}", exc_info=True)


            try:
                # STEP 3: Create a temporary file to store transaction realtime
                with open("tmp.csv", "a") as file:      
                    fieldname = ["SNACKS", "QTY", "PRICE", "TOTAL"]                  
                    writer = csv.DictWriter(file, fieldnames = fieldname)
                    # Create heading    
                    if file.tell() == 0:
                        writer.writeheader()    
                    writer.writerow({"SNACKS": snack, "QTY": quantity, "PRICE": unit_price, "TOTAL": unit_price * quantity})
            except Exception as f:
               logging.error(f"❌️ERROR: {f}", exc_info=True)
        cls.sales_summary()
        cls.daily_record()





    @classmethod
    def sales_summary(cls):
        summary = {}
        table = []
        grand_total = 0
        grand_qty = 0
        # STEP 5: Open the temporary file to print out sales summary
        print("\n======================================")     
        print("\n✅️ SALES SUMMARY✅️")
        print("DATE: ", now.date(), "\nTIME: ", now.strftime("%H:%M:%S"))
        print("\n")
        try:
            sn = 0

            with open("tmp.csv") as file:
                reader = csv.DictReader(file)
                for row in reader:
                    snack = row["SNACKS"]
                    qty = int(row["QTY"]) 
                    price = float(row["PRICE"])
                    total = float(row["TOTAL"])
                    # STEP 6: Print out sales summary 

                    if snack not in summary:
                        summary[snack] = ({"qty": 0, "total": 0, "price": 0})
                        summary[snack]["qty"] += qty
                        summary[snack]["total"] += total
                        summary[snack]["price"] += price
                headers = ["SN", "SNACKS", "QTY", "PRICE", "TOTAL"]
                for snack, data in summary.items():
                    sn += 1
                    grand_total += data["total"]
                    grand_qty += data["qty"]
                    table.append([sn, snack, data["qty"], f"{data["price"]:,.2f}", f"{data["total"]:,.2f}"])
                table.append([f"{Color.BOLD}{Color.YELLOW} GRAND TOTAL {Color.RESET}", "", f"{Color.BOLD}{Color.YELLOW}{grand_qty}{Color.RESET}", "", f"{Color.BOLD}{Color.YELLOW}{grand_total:,.2f} {Color.RESET}"])
                
            print(cls.tabulate(table, headers=headers))  
        except Exception as f:
            logging.error(f"❌️ERROR: {f}", exc_info=True)
    
        

    @classmethod
    def profit_loss_file(cls):
        try:
            print(f"\n❌️{Color.BOLD}{Color.CYAN}AUTOMATED DAILY SALES SUMMARY{Color.RESET}❌️")
            amount = int(input(f"\n{Color.BOLD}{Color.YELLOW}ENTER COST OF MARKET: {Color.RESET}"))
            with open("profit_loss.csv", "w") as file:
                fieldname = ["AMOUNT"]
                writer = csv.DictWriter(file, fieldnames= fieldname)
                if file.tell() == 0:
                    writer.writeheader()
                writer.writerow({"AMOUNT": amount})
        except Exception as f:
            logging.error(f"❌️Error: {f}", exc_info= True)
        
                    
    @classmethod
    def profit_loss(cls, total):
        try:
            with open("profit_loss.csv") as f:
                reader = csv.DictReader(f)
                for row in reader: 
                    amount = int(row['AMOUNT'])
                    if total - amount >= 1:             
                        print("\nPROFIT = ", total - amount)

                    elif total - amount <= 0:
                        print("\nLOSS = ", (total - amount))
        except Exception as f:
            logging.error(f"❌️Error: {f}", exc_info=True)
        





    @classmethod   
    def daily_record(cls):
        # CREATE SALES REPORT
        # STEP 1: Read data from tmp.csv file
        try:
            tmp_list = []
            with open("tmp.csv", newline='', encoding= "utf-8") as file:
                reader = csv.DictReader(file)
                for row in reader:
                    tmp_list.append(row)
            for tmp in tmp_list:
                snack = tmp["SNACKS"]
                qty = tmp["QTY"]
                price = tmp["PRICE"]
                total = tmp["TOTAL"]
                # STEP 2: Create a daily sales report
                with open("dailysalesreport.csv", "a") as file:
                    fieldname = ["DATE", "TIME", "SNACKS", "QTY", "PRICE", "TOTAL"]
                    writer = csv.DictWriter(file, fieldnames = fieldname)
                    #create heading
                    if file.tell() == 0:
                        writer.writeheader()
                    time = f"{now.hour}: {now.minute}"
                    writer.writerow({"DATE": now.date(), "TIME": time, "SNACKS": snack, "QTY": qty, "PRICE": price, "TOTAL": total})


        except Exception as f:
            logging.error(f"❌️ERROR: {f}", exc_info=True)


    @classmethod
    def delete_tmp(cls):
        # STEP: Delete tmp.csv file  
        try:  
            # Check if file exists
            if cls.os.path.exists("tmp.csv"):  
                # Delete file
                cls.os.remove("tmp.csv")  
                # Catch error if file missing
        except Exception as f:
            logging.error(f"❌️ERROR: {f}", exc_info=True)


if __name__ == "__main__":
    main()

    




