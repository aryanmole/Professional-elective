import tkinter as tk
from tkinter import ttk, messagebox

rules = [
    {"disease": "Flu", "symptoms": ["fever", "cough", "fatigue", "body pain"], "advice": "Rest, stay hydrated, and take fever reducers if needed."},
    {"disease": "Common Cold", "symptoms": ["sore throat", "cough", "runny nose", "sneezing"], "advice": "Drink warm fluids and rest well."},
    {"disease": "Migraine", "symptoms": ["headache", "nausea", "sensitivity to light"], "advice": "Avoid bright light and get proper sleep."},
    {"disease": "Dengue", "symptoms": ["fever", "rash", "body pain", "joint pain"], "advice": "Consult a doctor immediately and get a blood test."},
    {"disease": "COVID-19", "symptoms": ["fever", "cough", "loss of taste", "loss of smell", "fatigue"], "advice": "Isolate and get tested."},
    {"disease": "Typhoid", "symptoms": ["fever", "headache", "abdominal pain", "fatigue"], "advice": "Consult a doctor; blood test may be needed."},
    {"disease": "Malaria", "symptoms": ["fever", "chills", "sweating", "body pain"], "advice": "Seek medical help for malaria test."},
    {"disease": "Asthma", "symptoms": ["cough", "shortness of breath", "chest tightness"], "advice": "Use prescribed inhaler and avoid allergens."},
    {"disease": "Allergy", "symptoms": ["sneezing", "runny nose", "itchy eyes", "rash"], "advice": "Avoid allergens and take antihistamines."},
    {"disease": "Food Poisoning", "symptoms": ["nausea", "vomiting", "diarrhea", "abdominal pain"], "advice": "Drink plenty of fluids and rest."},
    {"disease": "Pneumonia", "symptoms": ["fever", "cough", "chest pain", "shortness of breath"], "advice": "Seek immediate medical attention."},
    
    {"disease": "Tuberculosis (TB)", "symptoms": ["cough", "fever", "weight loss", "night sweats"], "advice": "Get a chest X-ray and consult a doctor immediately."},
    {"disease": "Sinusitis", "symptoms": ["headache", "facial pain", "runny nose", "nasal congestion"], "advice": "Use steam inhalation and nasal decongestants."},
    {"disease": "Bronchitis", "symptoms": ["cough", "chest discomfort", "fatigue", "shortness of breath"], "advice": "Rest, drink fluids, and avoid smoke exposure."},
    {"disease": "Gastroenteritis", "symptoms": ["nausea", "vomiting", "diarrhea", "abdominal pain", "fatigue"], "advice": "Stay hydrated and rest. See a doctor if severe."},
    {"disease": "Chickenpox", "symptoms": ["fever", "rash", "itching", "fatigue"], "advice": "Avoid scratching and stay isolated until healed."},
    {"disease": "Urinary Tract Infection (UTI)", "symptoms": ["burning sensation", "frequent urination", "abdominal pain", "fever"], "advice": "Drink water and consult a doctor for antibiotics."},
    {"disease": "Anemia", "symptoms": ["fatigue", "pale skin", "dizziness", "shortness of breath"], "advice": "Eat iron-rich foods and consult a doctor for tests."},
    {"disease": "Depression", "symptoms": ["fatigue", "loss of interest", "sadness", "insomnia"], "advice": "Talk to a counselor or mental health professional."},
    {"disease": "Dehydration", "symptoms": ["fatigue", "dry mouth", "dizziness", "headache"], "advice": "Drink plenty of water and electrolytes."},
    {"disease": "Appendicitis", "symptoms": ["abdominal pain", "nausea", "vomiting", "fever"], "advice": "Seek emergency medical attention immediately."}
]

def match_rules(user_symptoms, rules):
    results = []
    for r in rules:
        req = set(r["symptoms"])
        present = req & set(user_symptoms)
        if not present:
            continue
        confidence = len(present) / len(req)
        results.append({
            "disease": r["disease"],
            "confidence": confidence,
            "matched": sorted(present),
            "advice": r["advice"]
        })
    results.sort(key=lambda x: x["confidence"], reverse=True)
    return results

# ---------- GUI FUNCTION ----------
def predict_disease():
    selected_symptoms = [symptom for symptom, var in symptom_vars.items() if var.get() == 1]

    if not selected_symptoms:
        messagebox.showwarning("Input Error", "Please select at least one symptom.")
        return

    matches = match_rules(selected_symptoms, rules)
    result_box.delete(1.0, tk.END)

    if not matches:
        result_box.insert(tk.END, "No likely disease found. Please consult a doctor.")
        return

    for i, m in enumerate(matches):
        if i == 0:
            result_box.insert(tk.END, f"⭐ Most Likely Disease: {m['disease']}\n", "highlight")
        else:
            result_box.insert(tk.END, f"\nDisease: {m['disease']}\n")
        result_box.insert(tk.END, f"Match Confidence: {m['confidence']*100:.1f}%\n")
        result_box.insert(tk.END, f"Matched Symptoms: {', '.join(m['matched'])}\n")
        result_box.insert(tk.END, f"Advice: {m['advice']}\n")

    result_box.insert(tk.END, "\n⚠️  This is not medical advice. Consult a doctor.\n")

# ---------- MAIN WINDOW ----------
root = tk.Tk()
root.title("Disease Prediction Expert System")
root.geometry("650x800")
root.config(bg="#f7f7f7")

title_label = ttk.Label(root, text="Disease Prediction Expert System", font=("Arial", 16, "bold"))
title_label.pack(pady=10)

info_label = ttk.Label(root, text="Select the symptoms you are experiencing:", font=("Arial", 11))
info_label.pack(pady=5)

# ---------- CHECKBOXES ----------
symptom_list = sorted({
    "fever", "cough", "fatigue", "sore throat", "runny nose", "headache", "rash", "body pain",
    "nausea", "vomiting", "diarrhea", "abdominal pain", "sensitivity to light", "joint pain",
    "loss of taste", "loss of smell", "shortness of breath", "chest pain", "chills", "sweating",
    "sneezing", "itchy eyes", "night sweats", "weight loss", "facial pain", "nasal congestion",
    "chest discomfort", "burning sensation", "frequent urination", "pale skin", "dizziness",
    "loss of interest", "sadness", "insomnia", "dry mouth", "itching"
})

symptom_vars = {}
frame = ttk.Frame(root)
frame.pack(pady=5)

for i, symptom in enumerate(symptom_list):
    var = tk.IntVar()
    chk = ttk.Checkbutton(frame, text=symptom.title(), variable=var)
    chk.grid(row=i//3, column=i%3, padx=10, pady=5, sticky="w")
    symptom_vars[symptom] = var

# ---------- BUTTON AND RESULT BOX ----------
predict_btn = ttk.Button(root, text="Predict Disease", command=predict_disease)
predict_btn.pack(pady=15)

result_box = tk.Text(root, height=18, width=75, wrap="word")
result_box.pack(pady=10)
result_box.tag_configure("highlight", foreground="green", font=("Arial", 12, "bold"))

root.mainloop()
