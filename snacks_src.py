#!/usr/bin/env python3

import snacks_main
from datetime import datetime

class Color:
    GREEN = "\033[92m"
    CYAN = "\033[96m"
    YELLOW = "\033[93m"
    RED = "\033[91m"
    RESET = "\033[0m"
    BOLD = "\033[1m"


now = datetime.now()
print("\n====================================")
print(f"✅️ {Color.BOLD}{Color.YELLOW}GOODYS TANTALYSING SNACKS {Color.RESET}✅️")
print("========≈=≈==≈======================")

print(f"{Color.BOLD}{Color.GREEN}DATE: {Color.RESET}{Color.RED}{now.strftime('%Y-%m-%d')}\n{Color.BOLD}{Color.GREEN}TIME: {Color.RESET}{Color.RED}{now.strftime('%H-%M-%S')}{Color.RESET}\n{Color.RED}☎️☎️:  +2347075640871{Color.RESET}\n{Color.GREEN}EMAIL: {Color.RESET}{Color.RED}goodys.tanta.snacks@gmail.com{Color.RESET}")
           
while True:
    try:
        sell = input(f"\n{Color.BOLD}{Color.CYAN}Type sell to make sales.\n\nMenu _ {Color.RESET}").strip().title()
        if sell == "Admin":
            break


        match sell:
            case "Sell":
                snacks_main.Sales.sales_transaction()
                snacks_main.Sales.delete_tmp()
            case _:
                pass
    except:
        pass


