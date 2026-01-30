"""
Lab 3: list
Replaces an item in the list with "binoculars" and prints the list using slice notation

Ryan Adkins 
1/29/2026
"""

from Lab3_ThyBruhMachine_add import reverse_list

reverse_list.pop(4)
reverse_list.insert(4, "binoculars")

print(reverse_list[0:3])
print(reverse_list[4])
print(reverse_list[5:])