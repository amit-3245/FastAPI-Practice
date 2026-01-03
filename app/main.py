from fastapi import FastAPI
import json
import os

# FastAPI app create
app = FastAPI()

# Current file ka path nikalna (safe way)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# patients.json ka full path banana
DATA_FILE = os.path.join(BASE_DIR, "patients.json")


# JSON file se data load karne ka function
def load_data():
    with open(DATA_FILE, "r") as f:
        data = json.load(f)
    return data


# =============================
# 1️⃣ HOME ROUTE
# =============================
@app.get("/")
def home():
    return {"message": "Patient Management System API"}


# =============================
# 2️⃣ ABOUT ROUTE
# =============================
@app.get("/about")
def about():
    return {"message": "This API manages patient records using FastAPI"}


# =============================
# 3️⃣ VIEW ALL PATIENTS
# =============================
@app.get("/patients")
def view_all_patients():
    data = load_data()
    return data


# =============================
# 4️⃣ PATH PARAMETER EXAMPLE
# =============================
# URL: /patient/P001
@app.get("/patient/{patient_id}")
def view_patient(patient_id: str):
    # Saara patient data load karo
    data = load_data()

    # Check karo patient_id exist karta hai ya nahi
    if patient_id in data:
        return data[patient_id]
    else:
        return {"error": "Patient not found"}


# =============================
# 5️⃣ QUERY PARAMETER EXAMPLE
# =============================
# URL: /search?disease=Fever
@app.get("/search")
def search_patient(disease: str):
    data = load_data()
    result = {}

    # Har patient ko check karo
    for pid, details in data.items():
        if details["disease"].lower() == disease.lower():
            result[pid] = details

    if result:
        return result
    else:
        return {"message": "No patient found with this disease"}


# =============================
# 6️⃣ PATH + QUERY PARAMETER TOGETHER
# =============================
# URL: /filter/P001?field=age
@app.get("/filter/{patient_id}")
def filter_patient(patient_id: str, field: str):
    data = load_data()

    if patient_id not in data:
        return {"error": "Patient not found"}

    # Agar field exist karta hai
    if field in data[patient_id]:
        return {field: data[patient_id][field]}
    else:
        return {"error": "Field not found"}
