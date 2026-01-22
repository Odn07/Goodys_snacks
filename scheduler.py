import sales_report

scheduler = sales_report.BlockingScheduler(timezone=sales_report.ZoneInfo("UTC"))                                           

sales_report.logging.info("Scheduler started")  

print("⏳Scheduler running... Press Ctrl+C to stop")       

scheduler.add_job(sales_report.weekly_record, trigger="interval", minutes= 1, id="sales_job", replace_existing=True)
try:                    
    scheduler.start()   
except (KeyboardInterrupt, SystemExit):         
    sales_report.logging.info("Daily report created")

