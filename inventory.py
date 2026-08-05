import csv


def read_inventory(filename):
    inventory = []

    try:
        with open(filename, mode="r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                try:
                    item = {
                        "SKU": row["SKU"],
                        "Item Name": row["Item Name"],
                        "Current Quantity": int(row["Current Quantity"]),
                        "Reorder Threshold": int(row["Reorder Threshold"])
                    }

                    inventory.append(item)

                except ValueError:
                    print("Invalid numeric value found. Row skipped.")

    except FileNotFoundError:
        print("Inventory file not found.")
        return []

    return inventory


def classify_stock(quantity, threshold):

    if quantity < threshold * 0.25:
        return "CRITICAL"

    elif quantity < threshold:
        return "LOW"

    else:
        return "IN STOCK"


def calculate_reorder(quantity, threshold):

    if quantity >= threshold:
        return 0

    return threshold * 2 - quantity


def display_report(inventory):

    report = []

    print("\n")
    print("=" * 75)
    print("                 INVENTORY REORDER ALERT REPORT")
    print("=" * 75)

    for item in inventory:

        quantity = item["Current Quantity"]
        threshold = item["Reorder Threshold"]

        status = classify_stock(quantity, threshold)

        reorder_qty = calculate_reorder(quantity, threshold)

        print(f"""
SKU                : {item['SKU']}
Item Name          : {item['Item Name']}
Current Quantity   : {quantity}
Threshold          : {threshold}
Stock Status       : {status}
Suggested Reorder  : {reorder_qty}
------------------------------------------------------------------
""")

        report.append({
            "SKU": item["SKU"],
            "Item Name": item["Item Name"],
            "Current Quantity": quantity,
            "Threshold": threshold,
            "Status": status,
            "Suggested Reorder": reorder_qty
        })

    return report


def export_report(report):

    with open("restock_report.csv", "w", newline="") as file:

        fields = [
            "SKU",
            "Item Name",
            "Current Quantity",
            "Threshold",
            "Status",
            "Suggested Reorder"
        ]

        writer = csv.DictWriter(file, fieldnames=fields)

        writer.writeheader()

        writer.writerows(report)

    print("Restock report exported successfully!\n")


def email_alert(report):

    print("=" * 75)
    print("                  SIMULATED EMAIL ALERT")
    print("=" * 75)

    low_stock = False

    for item in report:

        if item["Status"] != "IN STOCK":

            low_stock = True

            print(f"""
Subject : Inventory Restock Alert

Dear Warehouse Manager,

Item                : {item['Item Name']}
SKU                 : {item['SKU']}
Current Quantity    : {item['Current Quantity']}
Stock Status        : {item['Status']}
Suggested Reorder   : {item['Suggested Reorder']}

Please arrange restocking as soon as possible.

-------------------------------------------------------------
""")

    if not low_stock:
        print("All products are sufficiently stocked.")


def main():

    inventory = read_inventory("inventory.csv")

    if not inventory:
        return

    report = display_report(inventory)

    export_report(report)

    email_alert(report)


if __name__ == "__main__":
    main()