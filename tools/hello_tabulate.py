from tabulate import tabulate

name = input("Enter your name: ")

data = [
    ["Name", name],
    ["Course", "Open Source Software"],
    ["Tool", "Python"],
]

print(tabulate(data, headers=["Item", "Information"], tablefmt="grid"))
