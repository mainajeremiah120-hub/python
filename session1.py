# ========================================================
# HOSPITAL PATIENT RECORD MANAGEMENT SYSTEM (CareFlow Pro)
# ========================================================

# Requirement 3.4: External Library (PIP)
# Install via: pip install tabulate
from tabulate import tabulate

# =========================
# DATA STORAGE & BITWISE
# =========================

patients = []

# Requirement 3.3: Bitwise Operations (User Permissions)
# 0001 = Read, 0010 = Write, 0100 = Delete
READ = 1    
WRITE = 2   
DELETE = 4  

# Admin has all permissions: 1 | 2 | 4 = 7 (Binary 111)
admin_permission = READ | WRITE | DELETE

# =========================
# SYSTEM FUNCTIONS
# =========================

def add_patient():
    """Requirement 3.1, 3.2 & 3.5: Control Flow, Data Structures & Exceptions"""
    try:
        print("\n--- Register New Patient ---")
        name = input("Enter Patient Name: ").strip()
        if not name:
            print("Error: Name cannot be empty.")
            return

        age_input = input("Enter Patient Age: ")
        age = int(age_input)  # This triggers ValueError if not a number

        print("Conditions: Critical, Stable, Routine")
        condition = input("Enter Patient Condition: ").strip().lower()

        # Requirement 3.1: Nested/Complex Control Flow
        if condition == "critical":
            if age > 60:
                priority = "Emergency (High Risk)"
            else:
                priority = "Emergency"
        elif condition == "stable":
            if age > 60:
                priority = "Observation Required"
            else:
                priority = "Standard Monitoring"
        else:
            priority = "Normal"

        # Requirement 3.2: Dictionary storage
        patient = {
            "Name": name,
            "Age": age,
            "Condition": condition.capitalize(),
            "Priority": priority
        }

        patients.append(patient)
        print(f"\n[SUCCESS] {name} has been added to the registry.")

    except ValueError:
        # Requirement 3.5: Exception Handling
        print("\n[ERROR] Invalid input! Age must be a numerical value.")

def view_patients():
    """Requirement 3.2 & 3.4: Loops and Tabulate"""
    if not patients:
        print("\n[INFO] The patient registry is currently empty.")
        return

    print("\n--- CURRENT PATIENT RECORDS ---")
    # Tabulate handles the 'for loop' internally to display the list of dicts
    print(tabulate(patients, headers="keys", tablefmt="grid"))

def search_patient():
    """Requirement 3.2: For Loops for searching"""
    query = input("Search by Patient Name: ").strip().lower()
    results = []

    for patient in patients:
        if query in patient["Name"].lower():
            results.append(patient)

    if results:
        print("\n--- Search Results ---")
        print(tabulate(results, headers="keys", tablefmt="grid"))
    else:
        print(f"\n[!] No records matching '{query}' found.")

def check_permissions():
    """Requirement 3.3: Bitwise Logic (& operator)"""
    print("\n--- SYSTEM ACCESS CONTROL ---")
    print(f"Current Admin Bitmask: {bin(admin_permission)} (Integer: {admin_permission})")
    
    # Check individual bits
    access_list = []
    if admin_permission & READ: access_list.append(["READ", "GRANTED "])
    if admin_permission & WRITE: access_list.append(["WRITE", "GRANTED "])
    if admin_permission & DELETE: access_list.append(["DELETE", "GRANTED "])
    
    print(tabulate(access_list, headers=["Permission", "Status"], tablefmt="simple"))

def delete_patient():
    name_to_delete = input("Enter exact name to delete: ").strip().lower()
    global patients
    
    initial_count = len(patients)
    patients = [p for p in patients if p["Name"].lower() != name_to_delete]
    
    if len(patients) < initial_count:
        print(f"\n[SUCCESS] Record for '{name_to_delete}' removed.")
    else:
        print("\n[!] Patient not found.")

# =========================
# MAIN PROGRAM LOOP
# =========================

def main():
    """Requirement 3.2: While loop for main menu"""
    while True:
        print("\n" + "="*35)
        print("   HOSPITAL MANAGEMENT SYSTEM X")
        print("="*35)
        print("1. Add Patient")
        print("2. View All Records")
        print("3. Search Patient")
        print("4. Delete Patient")
        print("5. Check System Permissions")
        print("6. Exit")
        print("="*35)

        choice = input("Select Option (1-6): ").strip()

        if choice == "1":
            add_patient()
        elif choice == "2":
            view_patients()
        elif choice == "3":
            search_patient()
        elif choice == "4":
            delete_patient()
        elif choice == "5":
            check_permissions()
        elif choice == "6":
            print("\nShutting down system. Goodbye!")
            break
        else:
            print("\n[!] Invalid selection. Please enter a number between 1 and 6.")

if __name__ == "__main__":
    main()