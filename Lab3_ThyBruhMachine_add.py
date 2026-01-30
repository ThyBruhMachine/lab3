"""
Lab 3: list
Adds 5 items from the list and prints reverse sort

Ryan Adkins 
1/29/2026
"""
from Lab3_ThyBruhMachine_list import items

items.append("tablet")
items.append("mouse")
items.append("keyboard")
items.append("monitor")
items.append("desk")

print(sorted(items, reverse=True))