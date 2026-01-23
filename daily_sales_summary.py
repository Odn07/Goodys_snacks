import csv
from collections import defaultdict
from datetime import datetime
from tabulate import tabulate
import time
import sys
import logging
import snacks_main
from openpyxl import Workbook
import os
import platform
from plyer import notification      
from requests import Session        
import re
import json
import smtplib                      
from email.message import EmailMessage                                  
from email.utils import formatdate  
import mimetypes                     

EMAIL_SENDER = "odione07@gmail.com"
EMAIL_PASSWORD = "Emmanuel973#"
EMAIL_RECEIVER = "odione07@gmail.com"
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587



logging.basicConfig(filename="automation.log", level=logging.INFO, format="%(asctime)s - %(level name)s - %(message)s")

#Identify platforms
if "Android" in platform.platform():
    print("Running on Termux")
else:
    print("Running on Desktop/VPS")


#autonated file/process  to lock
LOCK_FILE = "daily_sales.lock"




now = datetime.now()
daily_file = str(now.date()) + "daily.csv"
daily_xlsx = str(now.date()) + "daily.xlsx"

class Color:                
    GREEN = "\033[92m"      
    CYAN = "\033[96m"       
    YELLOW = "\033[93m"     
    RED = "\033[91m"        
    RESET = "\033[0m"
    BOLD = "\033[1m"


def main():
    x=0


def send_email(subject, body, attachment_path=None):
    msg = EmailMessage()
    msg["From"] = EMAIL_SENDER
    msg["To"] = EMAIL_RECEIVER
    msg["Subject"] = subject
    msg["Date"] = formatdate(localtime=True)
    msg.set_content(body)

    if not os.path.exists(attachment_path):
        logging.warning("Attachment missing, email sent without file")

    elif attachment_path and os.path.exists(attachment_path):
        mime_type, _ = mimetypes.guess_type(attachment_path)
        maintype, subtype = (mime_type or "application/octet-stream").split("/")
        with open(attachment_path, "rb") as f:
            msg.add_attachment(f.read(), maintype=maintype, subtype=subtype, filename=os.path.basename(attachment_path))

    with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
        server.starttls()
        server.login(EMAIL_SENDER, EMAIL_PASSWORD)
        server.send_message(msg)



def daily_sales_summary():
    try:
        print(f"\n✅ {Color.BOLD}{Color.YELLOW}DAILY SALES SUMMARY ✅️{Color.RESET}\n{Color.GREEN}DATE: {Color.RESET}{Color.RED}{now.strftime('%Y-%m-%d')}{Color.RESET}\n{Color.GREEN}TIME:{Color.RESET}{Color.RED} {now.strftime('%H-%M-%S')}{Color.RESET}\n")


        summary = defaultdict(lambda: {"qty": 0, "total": 0})

        with open("dailysalesreport.csv", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                record_date = datetime.strptime(row["DATE"], "%Y-%m-%d").date() 
                if record_date >= now.date():
                    name = row["SNACKS"].strip()
                    qty = int(row["QTY"])
                    total = float(row["TOTAL"].replace(",", ""))

                    summary[name]["qty"] += qty
                    summary[name]["total"] += total

            # 👉 Sort by TOTAL (descending)
            sorted_summary = sorted(summary.items(), key=lambda x: x[1]["total"], reverse=True)

            table = []
            sn = 1
            grand_qty = 0
            grand_total = 0

            for name, values in sorted_summary:
                qty = values["qty"]
                total = values["total"]
                price = total / qty if qty else 0
                 # Create a daily file
                with open(daily_file, "a") as file:
                    fieldnames = ["SNACKS",  "QTY",  "PRICE", "TOTAL"]
                    writer = csv.DictWriter(file, fieldnames=fieldnames)
                    if file.tell() == 0:
                        writer.writeheader()
                    writer.writerow({"SNACKS": name, "QTY": qty, "PRICE": price, "TOTAL": total})                                               #Convert to xlsx file                       
                workbook = Workbook()
                worksheet = workbook.active
                with open(daily_file) as file:
                    reader = csv.reader(file)
                    for row in reader:
                        worksheet.append(row)               
                    workbook.save(daily_xlsx)
                    send_email(subject="Daily Sales Report", body="Hello,\n\nYour daily sales report has been generated successfully.\n\nRegards,\nSales Automation System", attachment_path=daily_xlsx)

                table.append([f"{Color.BOLD}{Color.CYAN}{sn}{Color.RESET}", name, f'{Color.BOLD}{Color.GREEN}{qty}{Color.RESET}', f"{price:,.2f}", f"{Color.BOLD}{Color.GREEN}{total:,.2f}{Color.RESET}"])

                grand_qty += qty
                grand_total += total
                sn += 1

            # 👉 Add GRAND TOTAL row
            table.append(["", f"{Color.BOLD}{Color.YELLOW}GRAND TOTAL{Color.RESET}", f"{Color.BOLD}{Color.YELLOW}{grand_qty}{Color.RESET}", "", f"{Color.BOLD}{Color.YELLOW}{grand_total:,.2f}{Color.RESET}"])

            headers = ["SN",  "SNACKS",  "QTY",  "PRICE", "TOTAL"]

            print(tabulate(table, headers=headers))

    except Exception as e:
        logging.error(f"❌️ERROR: {e}", exc_info=True)
        send_email("Daily Sales Report FAILED",f"The daily sales job failed.\n\nError: {e}")
                
    snacks_main.Sales.profit_loss(grand_total)



if __name__ == "__main__":
    try:
        if os.path.exists(LOCK_FILE):
            logging.warning("Job already running. Exiting.")
            sys.exit(0)

        open(LOCK_FILE, "w").close()

        snacks_main.Sales.profit_loss_file()   

        while True:
            try:
                print("\nSales Summmary loading... ")
                #logging.info("Start running script!")
                daily_sales_summary()
                #logging.info("Script completed running!")
            except Exception as e:
                logging.error(f"❌️Script failed to run successfully!: {e}", exc_info=True)
                sys.exit(1)
            time.sleep(3600)
    except Exception as e:
        logging.error(f"❌️ERROR: {e}", exc_info = True)                 
    finally:                        
        if os.path.exists(LOCK_FILE):
            os.remove(LOCK_FILE)
        logging.info("Lock released")
