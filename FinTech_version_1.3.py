def get_number(message):
    while True:
        try:
            value = float(input(message))
            return value
        except ValueError:
            print("Invalid input! please enter a number.")

while True:
    print("==========================================")
    print(" Select Language / ቋንቋ ይምረጡ / Selecciona idioma")
    print("1. English")
    print("2. አማርኛ")
    print("3. Español")

    language = input("Choose (1/2/3): ")

    while language not in ["1", "2", "3"]:
        print("Invalid choice!")
        language = input("Choose (1/2/3): ")

    return language
    welcome ={
        "1": "| ~~ WELCOME TO YOUR BUSINESS PROFIT CALCULATOR ~~ |",
        "2": "| ~~ እንኳን ወደ የንግድ ትርፍ ማስሊያው በደህና መጡ ~~ |",
        "3": "| ~~ BIENVENIDO A TU CALCULADORA DE GANANCIAS ~~ |"
    }
        
    print(welcome[language])   

    business_info= {
                    "1":  "Please enter the following business information:",
                    "2":  "እባክዎ የሚከተሉትን የንግድ መረጃዎች ያስገቡ:",
                    "3":  "Ingrese la siguiente información del negocio:"

    }

    print(business_info[language])
        
    #Business_info_inputs

def get_business_inputs(language):
    inputs ={
    "1":  {
        "selling_price": "Enter selling price per item:\n",
        "material_cost_per_item": "Enter material cost per item:\n",
        "quantity_sold": "Enter quantity sold:\n",
        "tax_percentage": "Enter tax percentage:\n"
        },

    "2":  {
        "selling_price": "የእቃውን የሽያጭ ዋጋ ያስገቡ:\n",
        "material_cost_per_item": "የእቃውን የግዢ ዋጋ ያስገቡ:\n",
        "quantity_sold": "የተሸጠውን ብዛት ያስገቡ:\n",
        "tax_percentage": "የግብር መቶኛ ያስገቡ:\n"
        },

    "3":  {
        "selling_price": "Ingrese el precio de venta por artículo:\n",
        "material_cost_per_item": "Ingrese el costo del material por artículo:\n",
        "quantity_sold": "Ingrese la cantidad vendida:\n",
        "tax_percentage": "Ingrese el porcentaje de impuestos:\n"
    }
    }

    selling_price = get_number(inputs[language]["selling_price"])

    material_cost_per_item = get_number(inputs[language]["material_cost_per_item"])

    quantity_sold = get_number(inputs[language]["quantity_sold"])

    tax_percentage = get_number(inputs[language]["tax_percentage"])
    
    return selling_price, material_cost_per_item, quantity_sold, tax_percentage
    
    
    # Calculations
    
def calculate_profit(selling_price, material_cost_per_item, quantity_sold, tax_percentage):
    
    revenue = selling_price * quantity_sold
    total_material_cost = material_cost_per_item * quantity_sold
    gross_profit = revenue - total_material_cost
    tax = gross_profit * (tax_percentage / 100)
    net_profit = gross_profit - tax
    if revenue != 0:
     profit_margin = (net_profit / revenue) * 100
    else:
     profit_margin = 0
    
    return revenue, total_material_cost, gross_profit, tax, net_profit

    report ={
            "1": "|~~ FINANCIAL REPORT ~~|",
            "2": "|~~ የፋይናንስ ሪፖርት ~~|",
            "3": "|~~ INFORME FINANCIERO ~~|"
    }
 #results
def display_report(language, revenue, total_material_cost, gross_profit, tax,net_profit, profit_margin):
    print(report[language])

    results = {
    "1": {
        "revenue": "Revenue:",
        "total_material_cost": "Total Material cost:",
        "gross_profit": "Gross profit:",
        "tax": "Tax amount:",
        "net_profit": "|Net profit:",
        "profit_margin": "|Profit margin:",

    },
    
    "2": {
        "revenue": "ጠቅላላ ገቢ:",
        "total_material_cost": "ጠቅላላ የእቃ ወጪ:",
        "gross_profit": "ጠቅላላ ትርፍ:",
        "tax": "የግብር መጠን:",
        "net_profit": "የተጣራ ትርፍ:",
        "profit_margin": "የትርፍ መጠን:",

    },

    "3": {
        "revenue": "Ingresos:",
        "total_material_cost": "Costo total del material:",
        "gross_profit": "Ganancia bruta:",
        "tax": "Cantidad de impuesto:",
        "net_profit": "Ganancia neta:",
        "profit_margin": "Margen de ganancia:",
    }

    } 

    print(results[language]["revenue"], round(revenue, 2))
    print(results[language]["total_material_cost"], round(total_material_cost, 2))
    print(results[language]["gross_profit"], round(gross_profit, 2))
    print(results[language]["tax"], round(tax, 2))
    print(results[language]["net_profit"], round(net_profit, 2))
    print(results[language]["profit_margin"], round(profit_margin, 2), "%")

def ask_to_repeat(language):
    again_message = {
        "1": "Do you want to calculate again? (yes/no): ",
        "2": "እንደገና ማስላት ይፈልጋሉ? (አዎ/አይ): ",
        "3": "¿Desea calcular otra vez? (sí/no): "
    }


    again_answers = {
        "1": {
            "yes": ["yes", "y"],
            "no": ["no", "n"]
        },

        "2": {
            "yes": ["አዎ", "አዎን"],
            "no": ["አይ", "አይደለም"]
        },

        "3": {
            "yes": ["sí", "si", "s"],
            "no": ["no", "n"]
        }
    }
    # Goodbye Messages
    goodbye = {
        "1": "Goodbye!",
        "2": "ደህና ሁኑ!",
        "3": "¡Adiós!"
    }

    # Thank You Messages
    thanks = {
        "1": "Thank you for using this calculator!",
        "2": "ይህን ማስሊያ ስለተጠቀሙ እናመሰግናለን!",
        "3": "¡Gracias por usar esta calculadora!"
    }

    invalid_again = {
    "1": "Please enter only 'yes' or 'no'.",
    "2": "እባክዎ 'አዎ' ወይም 'አይ' ብቻ ያስገቡ።",
    "3": "Por favor escriba solo 'sí' o 'no'."
}
    

   
    print(thanks[language])

  
    while True:
        again = input(again_message[language]).lower()

        if again in again_answers[language]["yes"]:
            return True

        elif again in again_answers[language]["no"]:
            print(goodbye[language])
            return False

        else:
            print(invalid_again[language])

def main():
    welcome = {
        "1": "| ~~ WELCOME TO YOUR BUSINESS PROFIT CALCULATOR ~~ |",
        "2": "| ~~ እንኳን ወደ የንግድ ትርፍ ማስሊያው በደህና መጡ ~~ |",
        "3": "| ~~ BIENVENIDO A TU CALCULADORA DE GANANCIAS ~~ |"
    }
    business_info = {
        "1": "Please enter the following business information:",
        "2": "እባክዎ የሚከተሉትን የንግድ መረጃዎች ያስገቡ:",
        "3": "Ingrese la siguiente información del negocio:"
    }
 
    while True:
        language = select_language()
        print(welcome[language])
        print(business_info[language])
 
        selling_price, material_cost_per_item, quantity_sold, tax_percentage = get_business_inputs(language)
 
        revenue, total_material_cost, gross_profit, tax, net_profit, profit_margin = calculate_profit(
            selling_price, material_cost_per_item, quantity_sold, tax_percentage
        )
 
        display_report(language, revenue, total_material_cost, gross_profit, tax, net_profit, profit_margin)
 
        if not ask_to_repeat(language):
            break
if __name__ == "__main__":
    main()
