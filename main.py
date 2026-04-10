
clients = []

def calculate_value(client_type, service_type, quantity):
    if client_type == "Particular":
        base_fee = 80000
    elif client_type == "EPS":
        base_fee = 5000
    elif client_type == "Prepaid":
        base_fee = 30000

    service_value = 0

    if client_type == "Particular":
        if service_type == "Cleaning":
            service_value = 60000
        elif service_type == "Filling":
            service_value = 80000
        elif service_type == "Extraction":
            service_value = 100000
        elif service_type == "Diagnosis":
            service_value = 50000

    elif client_type == "EPS":
        if service_type == "Cleaning":
            service_value = 0
        elif service_type == "Filling":
            service_value = 40000
        elif service_type == "Extraction":
            service_value = 40000
        elif service_type == "Diagnosis":
            service_value = 0

    elif client_type == "Prepaid":
        if service_type == "Cleaning":
            service_value = 0
        elif service_type == "Filling":
            service_value = 10000
        elif service_type == "Extraction":
            service_value = 10000
        elif service_type == "Diagnosis":
            service_value = 0

    total = base_fee + (service_value * quantity)
    return total


num_clients = int(input("Enter number of clients: "))

for i in range(num_clients):
    print("\nClient", i + 1)

    id_number = input("ID: ")
    name = input("Name: ")
    phone = input("Phone: ")
    client_type = input("Client type (Particular/EPS/Prepaid): ")
    service_type = input("Service type (Cleaning/Filling/Extraction/Diagnosis): ")

    if service_type in ["Cleaning", "Diagnosis"]:
        quantity = 1
    else:
        quantity = int(input("Quantity: "))

    total_payment = calculate_value(client_type, service_type, quantity)

    client = {
        "id": id_number,
        "name": name,
        "phone": phone,
        "client_type": client_type,
        "service_type": service_type,
        "quantity": quantity,
        "total": total_payment
    }

    clients.append(client)



total_income = 0
extraction_count = 0

for c in clients:
    total_income += c["total"]
    if c["service_type"] == "Extraction":
        extraction_count += 1

print("\n--- RESULTS ---")
print("Total clients:", len(clients))
print("Total income:", total_income)
print("Extraction patients:", extraction_count)
# Sort clients by total (highest to lowest)
clients.sort(key=lambda x: x["total"], reverse=True)

print("\n--- SORTED CLIENTS (Highest to Lowest) ---")
for c in clients:
    print(c["name"], "-", c["total"])


# Search client by ID
search_id = input("\nEnter ID to search: ")

found = False

for c in clients:

    if c["id"] == search_id:
        print("\nClient found:")
        print("Name:", c["name"])
        print("ID:", c["id"])
        print("Phone:", c["phone"])
        print("Client type:", c["client_type"])
        print("Service:", c["service_type"])
        print("Quantity:", c["quantity"])
        print("Total:", c["total"])
        found = True
        break

if not found:
    print("Client not found")
