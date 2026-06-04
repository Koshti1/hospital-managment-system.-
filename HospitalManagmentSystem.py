import json
import os
from datetime import datetime

# File names
PATIENT_FILE = "patients.json"
DOCTOR_FILE = "doctors.json"
APPOINTMENT_FILE = "appointments.json"

# ------------------ Helper Functions ------------------ #
def load_data(filename):
    if not os.path.exists(filename):
        return []
    with open(filename, "r") as file:
        try:
            return json.load(file)
        except json.JSONDecodeError:
            return []

def save_data(filename, data):
    with open(filename, "w") as file:
        json.dump(data, file, indent=4)

def generate_id(data):
    return max([item["id"] for item in data], default=0) + 1

def input_number(prompt):
    while True:
        value = input(prompt)
        if value.isdigit():
            return int(value)
        print("Please enter a valid number!")

# ------------------ Patient Functions ------------------ #
def add_patient():
    data = load_data(PATIENT_FILE)
    print("\n--- Add New Patient ---")
    name = input("Name: ")
    age = input_number("Age: ")
    gender = input("Gender: ")
    disease = input("Disease: ")
    admission_date = input("Admission Date (YYYY-MM-DD): ")

    patient = {
        "id": generate_id(data),
        "name": name,
        "age": age,
        "gender": gender,
        "disease": disease,
        "admission_date": admission_date,
        "discharge_date": "",
        "doctor_id": None,
        "visit_history": []  # List of past visits
    }
    patient["visit_history"].append({
        "date": admission_date,
        "disease": disease,
        "doctor_id": None,
        "notes": "First visit"
    })

    data.append(patient)
    save_data(PATIENT_FILE, data)
    print(f"Patient added successfully with ID {patient['id']}!")

def view_patients():
    data = load_data(PATIENT_FILE)
    if not data:
        print("No patient records found.")
        return
    print("\n--- All Patients ---")
    for p in data:
        print(f"ID: {p['id']}, Name: {p['name']}, Age: {p['age']}, Gender: {p['gender']}, Disease: {p['disease']}, Admission: {p['admission_date']}, Discharge: {p['discharge_date']}, Doctor ID: {p['doctor_id']}")
        print("  Visit History:")
        for v in p["visit_history"]:
            print(f"    Date: {v['date']}, Disease: {v['disease']}, Doctor ID: {v['doctor_id']}, Notes: {v['notes']}")

def update_patient():
    data = load_data(PATIENT_FILE)
    pid = input_number("Enter Patient ID to update: ")
    for p in data:
        if p["id"] == pid:
            p["name"] = input(f"Name ({p['name']}): ") or p["name"]
            age = input(f"Age ({p['age']}): ")
            p["age"] = int(age) if age.isdigit() else p["age"]
            p["gender"] = input(f"Gender ({p['gender']}): ") or p["gender"]
            disease = input(f"Disease ({p['disease']}): ") or p["disease"]
            p["disease"] = disease
            p["discharge_date"] = input(f"Discharge Date ({p['discharge_date']}): ") or p["discharge_date"]

            visit_date = datetime.now().strftime("%Y-%m-%d")
            p["visit_history"].append({
                "date": visit_date,
                "disease": disease,
                "doctor_id": p["doctor_id"],
                "notes": "Updated visit"
            })

            save_data(PATIENT_FILE, data)
            print("Patient updated successfully!")
            return
    print("Patient ID not found.")

# ------------------ Doctor Functions ------------------ #
def add_doctor():
    data = load_data(DOCTOR_FILE)
    print("\n--- Add New Doctor ---")
    name = input("Name: ")
    specialty = input("Specialty: ")
    doctor = {
        "id": generate_id(data),
        "name": name,
        "specialty": specialty
    }
    data.append(doctor)
    save_data(DOCTOR_FILE, data)
    print(f"Doctor added successfully with ID {doctor['id']}!")

def view_doctors():
    data = load_data(DOCTOR_FILE)
    if not data:
        print("No doctors found.")
        return
    print("\n--- All Doctors ---")
    for d in data:
        print(f"ID: {d['id']}, Name: {d['name']}, Specialty: {d['specialty']}")

# ------------------ Appointment Functions ------------------ #
def schedule_appointment():
    patients = load_data(PATIENT_FILE)
    doctors = load_data(DOCTOR_FILE)
    appointments = load_data(APPOINTMENT_FILE)

    if not patients or not doctors:
        print("Please add patients and doctors first.")
        return

    print("\n--- Schedule Appointment ---")
    patient_id = input_number("Enter Patient ID: ")
    doctor_id = input_number("Enter Doctor ID: ")
    date = input("Appointment Date (YYYY-MM-DD): ")
    time = input("Appointment Time (HH:MM): ")

    if not any(p["id"] == patient_id for p in patients):
        print("Patient ID not found.")
        return
    if not any(d["id"] == doctor_id for d in doctors):
        print("Doctor ID not found.")
        return

    appointment = {
        "id": generate_id(appointments),
        "patient_id": patient_id,
        "doctor_id": doctor_id,
        "date": date,
        "time": time,
        "status": "Pending"
    }
    appointments.append(appointment)
    save_data(APPOINTMENT_FILE, appointments)
    print("Appointment scheduled successfully!")

def view_appointments():
    appointments = load_data(APPOINTMENT_FILE)
    if not appointments:
        print("No appointments found.")
        return
    print("\n--- All Appointments ---")
    for a in appointments:
        print(f"ID: {a['id']}, Patient ID: {a['patient_id']}, Doctor ID: {a['doctor_id']}, Date: {a['date']}, Time: {a['time']}, Status: {a['status']}")

def update_appointment_status():
    appointments = load_data(APPOINTMENT_FILE)
    aid = input_number("Enter Appointment ID to update status: ")
    for a in appointments:
        if a["id"] == aid:
            print(f"Current status: {a['status']}")
            new_status = input("Enter new status (Pending/Completed/Cancelled): ")
            if new_status in ["Pending", "Completed", "Cancelled"]:
                a["status"] = new_status
                save_data(APPOINTMENT_FILE, appointments)
                print("Appointment status updated successfully!")
                return
            else:
                print("Invalid status!")
                return
    print("Appointment ID not found.")

# ------------------ Billing ------------------ #
def generate_bill():
    patients = load_data(PATIENT_FILE)
    pid = input_number("Enter Patient ID for billing: ")
    for p in patients:
        if p["id"] == pid:
            if not p["discharge_date"]:
                print("Patient is not discharged yet!")
                return
            admission = datetime.strptime(p["admission_date"], "%Y-%m-%d")
            discharge = datetime.strptime(p["discharge_date"], "%Y-%m-%d")
            days = (discharge - admission).days or 1
            amount = days * 500
            print(f"Patient: {p['name']}, Days Admitted: {days}, Total Bill: ₹{amount}")
            return
    print("Patient ID not found.")

# ------------------ Main Menu ------------------ #
def main_menu():
    while True:
        print("\n=== Hospital Management System ===")
        print("1. Add Patient")
        print("2. View Patients")
        print("3. Update Patient / Add Visit")
        print("4. Add Doctor")
        print("5. View Doctors")
        print("6. Schedule Appointment")
        print("7. View Appointments")
        print("8. Update Appointment Status")
        print("9. Generate Bill")
        print("10. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            add_patient()
        elif choice == "2":
            view_patients()
        elif choice == "3":
            update_patient()
        elif choice == "4":
            add_doctor()
        elif choice == "5":
            view_doctors()
        elif choice == "6":
            schedule_appointment()
        elif choice == "7":
            view_appointments()
        elif choice == "8":
            update_appointment_status()
        elif choice == "9":
            generate_bill()
        elif choice == "10":
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice! Please select 1-10.")

if __name__ == "__main__":
    main_menu()
