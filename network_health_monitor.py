from decimal import Decimal, InvalidOperation

 

def Input(values):

    while True:

        raw_value = input(values).strip()

        try:

            value = Decimal(raw_value)

            if value.is_nan() or value.is_infinite():

                print("Invalid input. Please enter a finite number.")

                continue

               

            elif 0 <= value <= 100  :

                return value

            else:

                print("Invalid input. Please enter 0 or a positive amount.")

 

        except InvalidOperation:

            print("Invalid input. Please enter a valid number.")

            continue

 

def failed_KPI(csr , dcr , availability):

    s = []

    if csr <98 :

        s.append("CSR")

   

    if dcr >1 :

       

        s.append("DCR")

   

    if availability < 99:

       

        s.append("Availability")

    return s

 

def network_health(csr,dcr,availability):

    if csr >= 98 and dcr <= 1 and availability >= 99:

        return "HEALTHY"

    elif csr >= 95 and availability >= 98 :

        return "WARNING"

    else:

        return "CRITICAL"

   

 

cell_Id = input("Enter the Cell ID :")

call_Success_Rate = Input("Enter the Cell Success Rate (%):")

drop_Call_Rate = Input("Enter the Drop Call Rate (%):")

network_Availability = Input("Enter the Network Availability (%):")

 

network_Health = network_health(call_Success_Rate , drop_Call_Rate , network_Availability)

failed_kpi_names = failed_KPI(call_Success_Rate , drop_Call_Rate , network_Availability)

 

print("\n----- Network Health Report -----")

print("CELL ID:" , cell_Id)

print("CSR:", str(call_Success_Rate) + "%")

print("DCR:", str(drop_Call_Rate) + "%")

print("Availability:", str(network_Availability) + "%")

print("Network Health:" , network_Health)

print("Failed KPIs:", len(failed_kpi_names))

print("Failed KPI Names:" , ', '.join(failed_kpi_names) if failed_kpi_names else "None")