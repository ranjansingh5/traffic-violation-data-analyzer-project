violations = []

def add_violation():
    name = input("Driver name: ")
    vtype = input("Violation type: ")
    fine = float(input("Fine amount: "))
    time = input("Time (Morning/Evening): ")

    violations.append({
        "name": name,
        "type": vtype,
        "fine": fine,
        "time": time
    })
    print("✅ Violation recorded")

def analyze():
    if not violations:
        print("No data")
        return

    type_count = {}
    total_fine = 0

    for v in violations:
        type_count[v["type"]] = type_count.get(v["type"], 0) + 1
        total_fine += v["fine"]

    common = max(type_count, key=type_count.get)

    print("\n🚦 Violation Analysis")
    print("Most Common Violation:", common)
    print("Total Fine Collected:", total_fine)

def menu():
    while True:
        print("\n1. Add Violation\n2. Analyze\n3. Exit")
        ch = input("Choice: ")
        if ch == "1":
            add_violation()
        elif ch == "2":
            analyze()
        else:
            break

menu()
