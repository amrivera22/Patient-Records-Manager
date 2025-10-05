import json

FILENAME = "patients.json"

# load existing records if file exists

try:
    with open(FILENAME, "r") as f:
        patients = json.load(f)
except FileNotFoundError:
    patients = {
        "Ana": {"age": 67, "condition": "diabetes"},
        "Mai": {"age": 10, "condition": "asthma"},
        "Eli": {"age": 61, "condition": "hypertension"}
    }

while True:
    print("\nPatient Records Manager")
    print("1. Add patient")
    print("2. Update patient")
    print("3. Delete patient")
    print("4. View all patients")
    print("5. Exit")
    print("6. Search for a patient.")

    choice = input("Enter choice: ")

    if choice == "1":
        # Add patient
        name = input("enter patient name: ")
        if name in patients:
            print(f"{name} already exists.")
        else:
            age = int(input("Enter patient age: "))
            condition = input("Enter patient condition: ")
            patients[name] = {"age": age, "condition": condition}
            print(f"{name} added.")

    elif choice == "2":
        #Update patient
        name = input("Enter patient name to update: ")
        if name in patients:
            age = int(input("Enter new age: "))
            condition = input("Enter new condition: ")
            patients[name] = {"age": age, "condition": condition}
            print(f"{name}'s age updated to {age}.")
        else:
            print(f"{name} not found in records.")

    elif choice == "3":
        #Delete object
        name = input("Enter patient name to delete: ")
        if name in patients:
            del patients[name]
            print(f"{name} removed from records.")
        else:
            print(f"{name} not found in records.")

    elif choice == "4":
        #View all patients
        print("Current patient records:")
        for name, info in patients.items():
            print(f" - {name}: Age {info['age']}, Condition: {info['condition']}")

    elif choice == "5":
        # SAve to file and exit
        with open(FILENAME, "w") as f:
            json.dump(patients, f, indent=4)
        print("Records saved. ...")

    elif choice == "6":
        name = input("Enter patient name to search: ")
        if name in patients:
            info = patients[name]
            print(f"{name} found: Age {info['age']}, Condition: {info['condition']}")
        else:
            print(f"{name} not found in records.")
            break

    else:
        print("Inavlid choice. Please select 1-5.")
