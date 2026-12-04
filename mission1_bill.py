# Bill Info
customer_name = input("Customer Name: ")
billing_month = input("Billing Month: ")
unit = float(input("Total Consumption: "))

#Bill Slab

# if unit<0:
#     print("Consumption Can't be Negative")
# else:
    
#     charge1 = 0
#     charge2 = 0
#     charge3 = 0
#     charge4 = 0
    
#     if unit <= 75:
#         bill_fare = 5
#         charge1 = bill_fare * unit
#     else:    
#         if unit > 75 and unit <= 200:
#             bill_fare = 7
#             charge2 = 75 * 5 + bill_fare * (unit - 75)
#         else:
#             if unit > 200 and unit <= 300:
#                 bill_fare = 8
#                 charge3 = 75 * 5 + 125 * 7 + bill_fare * (unit - 200)
#             else:
#                 if unit > 300:
#                     bill_fare = 10
#                     charge4 = 75 * 5 + 125 * 7 + 100 * 8 + bill_fare * (unit - 300)
                    
    # electricity_charge = charge1 + charge2 + charge3 + charge4
    # demand_charge = 50
    # subtotal_bill = electricity_charge + demand_charge
    # vat = subtotal_bill * 5/100
    # total_bill = subtotal_bill + vat

    # #output

    # print("Electricity Bill")
    # print(f"Bill for the Month of {billing_month}")

    # print("Customer Information")

    # print(f"Customer Name: {customer_name}")
    # print(f"Billing Month: {billing_month}")
    # print(f"Total Electricity Consumption: {unit:.2f}")

    # print(f"Electricity Charge: {electricity_charge:.2f}")
    # print(f"Demand Charge: {demand_charge:.2f}")
    # print(f"VAT (5% on Principal Amount): {vat:.2f}")
    
    # print(f"Total Electricity Charge = {total_bill:.2f}")

    # # Additional 

    # print(f"Electricity Charge for 1st slab from 1 to 75 units: taka {charge1}")
    # print(f"Electricity Charge for 2nd slab from 76 to 200 units: taka {charge2}")
    # print(f"Electricity Charge for 3rd slab from 201 to 300 units: taka {charge3}")
    # print(f"Electricity Charge for 4th slab from 300 units to above: taka {charge4}")

unit1 = 0
unit2 = 0
unit3 = 0
unit4 = 0
charge1 = 0
charge2 = 0
charge3 = 0
charge4 = 0
fair_slab4 = 10
fair_slab3 = 8
fair_slab2 = 7
fair_slab1 = 5

if unit<0:
    print("Consumption Can't be Negative")
else:
    if unit > 300:
        unit4 = unit - 300
        unit3 = 100
        unit2 = 125
        unit1 = 75 
        charge4 = fair_slab4 * unit4
        charge3 = fair_slab3 * unit3
        charge2 = fair_slab2 * unit2
        charge1 = fair_slab1 * unit1 
    elif unit > 200 and unit <= 300:
        unit3 = unit - 200
        unit2 = 125
        unit1 = 75
        charge3 = fair_slab3 * unit3
        charge2 = fair_slab2 * unit2
        charge1 = fair_slab1 * unit1 
    elif unit > 75 and unit <= 200:
        unit2 = unit - 75
        unit1 = 75
        charge2 = fair_slab2 * unit2
        charge1 = fair_slab1 * unit1 
    else:
        unit1 = unit
        charge1 = fair_slab1 * unit1
    
    electricity_charge = charge1 + charge2 + charge3 + charge4
    demand_charge = 50
    subtotal_bill = electricity_charge + demand_charge
    vat = subtotal_bill * 5/100
    total_bill = subtotal_bill + vat
    
     #output
    
    print("Electricity Bill")
    print(f"Bill for the Month of {billing_month}")
    
    print("Customer Information")
    
    print(f"Customer Name: {customer_name}")
    print(f"Billing Month: {billing_month}")
    print(f"Total Electricity Consumption: {unit:.2f}")
    
    print(f"Electricity Charge: {electricity_charge:.2f}")
    print(f"Demand Charge: {demand_charge:.2f}")
    print(f"VAT (5% on Principal Amount): {vat:.2f}")
        
    print(f"Total Electricity Charge = {total_bill:.2f}")
    
    # Additional 
    
    print(f"Electricity Charge for 1st slab from 1 to 75 units: taka {charge1}")
    print(f"Electricity Charge for 2nd slab from 76 to 200 units: taka {charge2}")
    print(f"Electricity Charge for 3rd slab from 201 to 300 units: taka {charge3}")
    print(f"Electricity Charge for 4th slab from 300 units to above: taka {charge4}")
            