def get_number(message):
    while True:
        try:
            value = float(input(message))
            return value
        except ValueError:
            print("Invalid input! please enter a number.")
print(" ----------------------------------------------------")
print(" | ~~ WELCOME TO YOUR BUSINESS PROFIT CALCULATOR ~~ |")
print(" ----------------------------------------------------")
print("Let's begin!")
user_name = str(input("Enter your name: \n"))
print("Hello " + user_name ) 
 
# Business info inputs
print("please enter the following Business Informations correctly:-")
sppt = get_number("Enter selling price per item:\n")
mcpt =get_number("Enter material cost per item: \n")
qs = get_number("Enter quantity sold: \n")
tp = get_number("Enter tax percentage: \n")

# calculations
revenue = sppt * qs
material_cost = mcpt * qs
gross_profit = revenue - material_cost
tax = gross_profit * (tp / 100)
net_profit = gross_profit - tax
profit_margin = (net_profit / revenue) * 100

print("|~~ FINANCIAL REPORT ~~|")

print("------------------------------------------")
print("|your revenue is:"   ,revenue,            "|")
print("|your material cost is:" ,material_cost,  "|")
print("|your gross profit is:" ,gross_profit,    "|")
print("|your tax is:" ,tax, "based on your input  |")
print("|your net profit:" ,net_profit,           "|")
print("|your profit margin is:" ,profit_margin,  "|")
print("------------------------------------------")

print("=====================================================")
print("every successful business starts with good decisions!")
print("=====================================================")
print("Thank you for using this calculator!")
