def get_number(message):
    while True:
        try:
            value = float(input(message))
            return value
        except ValueError:
            print("Invalid input! please enter a number.")


print("==========================================")
print(" Select Language / ቋንቋ ይምረጡ / Selecciona idioma")
print("1. English")
print("2. አማርኛ")
print("3. Español")
print("==========================================")

language = input("Choose (1/2/3): ")

while language not in ["1", "2", "3"]:
    print("Invalid choice!")
    language = input("Choose (1/2/3): ")


if language == "1":
    print(" ----------------------------------------------------")
    print(" | ~~ WELCOME TO YOUR BUSINESS PROFIT CALCULATOR ~~ |")
    print(" ----------------------------------------------------")
    print("Let's begin!")

elif language == "2":
    print(" ----------------------------------------------------")
    print(" | ~~ እንኳን ወደ የንግድ ትርፍ ማስሊያው በደህና መጡ ~~ |")
    print(" ----------------------------------------------------")
    print("እንጀምር!")

else:
    print(" ----------------------------------------------------")
    print(" | ~~ BIENVENIDO A TU CALCULADORA DE GANANCIAS ~~ |")
    print(" ----------------------------------------------------")
    print("¡Comencemos!")


# Business information

if language == "1":
    print("Please enter the following business information:")

elif language == "2":
    print("እባክዎ የሚከተሉትን የንግድ መረጃዎች ያስገቡ:")

else:
    print("Ingrese la siguiente información del negocio:")


# Inputs

if language == "1":
    sppi = get_number("Enter selling price per item:\n")
    mcpi = get_number("Enter material cost per item:\n")
    qs = get_number("Enter quantity sold:\n")
    tp = get_number("Enter tax percentage:\n")

elif language == "2":
    sppi = get_number("የእቃውን የሽያጭ ዋጋ ያስገቡ:\n")
    mcpi = get_number("የእቃውን የግዢ ዋጋ ያስገቡ:\n")
    qs = get_number("የተሸጠውን ብዛት ያስገቡ:\n")
    tp = get_number("የግብር መቶኛ ያስገቡ:\n")

else:
    sppi = get_number("Ingrese el precio de venta por artículo:\n")
    mcpi = get_number("Ingrese el costo del material por artículo:\n")
    qs = get_number("Ingrese la cantidad vendida:\n")
    tp = get_number("Ingrese el porcentaje de impuestos:\n")


# Calculations

revenue = sppi * qs
material_cost = mcpi * qs
gross_profit = revenue - material_cost
tax = gross_profit * (tp / 100)
net_profit = gross_profit - tax
profit_margin = (net_profit / revenue) * 100


# Report

if language == "1":
    print("|~~ FINANCIAL REPORT ~~|")

elif language == "2":
    print("|~~ የፋይናንስ ሪፖርት ~~|")

else:
    print("|~~ INFORME FINANCIERO ~~|")


if language == "1":

    print("|Revenue:", revenue, "|")
    print("|Material cost:", material_cost, "|")
    print("|Gross profit:", gross_profit, "|")
    print("|Tax:", tax, "|")
    print("|Net profit:", net_profit, "|")
    print("|Profit margin:", profit_margin, "%|")


elif language == "2":

    print("|ጠቅላላ ገቢ:", revenue, "|")
    print("|የእቃ ወጪ:", material_cost, "|")
    print("|ጠቅላላ ትርፍ:", gross_profit, "|")
    print("|ግብር:", tax, "|")
    print("|የተጣራ ትርፍ:", net_profit, "|")
    print("|የትርፍ መጠን:", profit_margin, "%|")


else:

    print("------------------------------------------")
    print("|Ingresos:", revenue, "|")
    print("|Costo del material:", material_cost, "|")
    print("|Ganancia bruta:", gross_profit, "|")
    print("|Impuesto:", tax, "|")
    print("|Ganancia neta:", net_profit, "|")
    print("|Margen de ganancia:", profit_margin, "%|")
    print("------------------------------------------")


# Ending message

if language == "1":
    print("Thank you for using this calculator!")

elif language == "2":
    print("ይህን ማስሊያ ስለተጠቀሙ እናመሰግናለን!")

else:
    print("¡Gracias por usar esta calculadora!")