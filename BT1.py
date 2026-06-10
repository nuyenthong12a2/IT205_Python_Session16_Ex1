
patient_diagnoses = ["Sốt Xuất Huyết"]

def add_diagnosis(raw_diagnosis, current_list):
   
    cleaned_diagnosis = raw_diagnosis.strip().title()
    
  
    current_list.append(cleaned_diagnosis)
    
    return current_list

new_diagnosis = "  viEm phE QUan  "

updated_diagnoses = add_diagnosis(new_diagnosis, patient_diagnoses)


print("Hồ sơ bệnh án (Các chẩn đoán):", updated_diagnoses)