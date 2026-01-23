import os
os.chdir("/data/data/com.termux/files/home/Home/goodys_snacks/")    


import time
from datetime import datetime, timedelta
import csv                    
import sys
import logging              
from apscheduler.schedulers.blocking import BlockingScheduler       
from zoneinfo import ZoneInfo
from openpyxl import Workbook
import platform



now = datetime.now()   
weekly_xlsx = str(now.date()) + "weekly_xlsx"
monthly_xlsx = str(now.date()) + "monthly.xlsx"



#Identify platforms
if "Android" in platform.platform():
    print("Running on Termux")
else:
    print("Running on Desktop/VPS")

#autonated file/process  to lock
LOCK_FILE = "sales_report.lock"



logging.basicConfig(
        filename="automation.log",            
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s")



def main():
    s=0


def weekly_record():
    try:
        logging.info("Creating weekly report...")
        print("Creating Weekly report...")

        now = datetime.now()
        today = now.date()
        seven_days_ago = today - timedelta(days=7)

        weekly_rows = []

        # STEP 1: Read daily sales file
        with open("dailysalesreport.csv", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                record_date = datetime.strptime(row["DATE"], "%Y-%m-%d").date()

                if seven_days_ago <= record_date <= today:
                    weekly_rows.append(row)

        # STEP 2: Write weekly CSV
        fieldnames = ["DATE", "TIME", "SNACKS", "QTY", "PRICE", "TOTAL"]

        with open("weekly_report.csv", "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()

            for row in weekly_rows:
                writer.writerow(row)

        # STEP 3: Convert CSV to Excel
        workbook = Workbook()
        worksheet = workbook.active

        with open("weekly_report.csv", newline="", encoding="utf-8") as f:
            reader = csv.reader(f)
            for row in reader:
                worksheet.append(row)

        workbook.save(weekly_xlsx)

        print("Weekly report successfully created!")
        logging.info("Weekly report successfully created!")

    except Exception as e:
        logging.error(f"Weekly report failed: {e}", exc_info=True)
        print("Weekly report failed. Check logs.")




def delete_file():
    #Check if file exists  
    try:
        if os.path.exists("monthlysalesreport.csv"):            
            # Delete file   
            os.remove("dailysalesreport.csv")
            # Catch error if file missing       
    except Exception as e:
        logging.error(f"Sales job failed: {e}", exc_info=True)   



def monthly_record():
    try:       
        print("Creating Monthly report... ")               
        logging.info("Monthly report successfully created!")
        workbook = Workbook()
        worksheet = workbook.active 
        with open("dailysalesreport.csv", newline ='', encoding= "utf-8") as f:           
            reader = csv.reader(f)  
            for row in reader:      
                worksheet.append(row)
            workbook.save(monthly_xlsx)
        print("Monthly report successfully created!")           
        logging.info("Monthly report successfully created!")

        # Check if file exists
        if os.path.exists(monthly_xlsx):                        
            # Delete file   
            os.remove("dailysalesreport.csv")

    # Catch error if file missing
    except Exception as e:
        logging.error(f"Sales job failed: {e}", exc_info=True)   



if __name__ == "__main__":
    try:
        if os.path.exists(LOCK_FILE):
            logging.warning("Job already running. Exiting.")            
            sys.exit(0)                      

        open(LOCK_FILE, "w").close()


        while True:
            print("⌛️File Loading... ")
            if (now.day) % 7 == 0:
                weekly_record()
            if (now.day) % 28 == 0:
                monthly_record()
            time.sleep(86400)
    except Exception as e:
        logging.error(f"❌️Error: {e}", exc_info=True)
    finally:                    
        if os.path.exists(LOCK_FILE):
            os.remove(LOCK_FILE)    
        logging.info("Lock released")

    


