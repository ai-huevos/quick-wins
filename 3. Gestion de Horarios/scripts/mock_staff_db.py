import pandas as pd
import os

def generate_staff_db(output_file="mock_staff_db.xlsx"):
    print(f"--- Generating Mock Staff DB: {output_file} ---")
    
    # 16 Staff total
    # 14 Room Cleaners (Camarera)
    # 2 Apartment Cleaners (Auxiliar)
    # All female (based on briefing context "female only" for HK usually, but let's mix to check logic if needed, 
    # though constraints said HK is female 40h. Let's stick to the constraint: HK = female.)
    
    staff_list = [
        {"ID": 101, "Name": "Maria Perez", "Role": "Room", "Gender": "F"},
        {"ID": 102, "Name": "Ana Gomez", "Role": "Room", "Gender": "F"},
        {"ID": 103, "Name": "Luisa Fernandez", "Role": "Room", "Gender": "F"},
        {"ID": 104, "Name": "Sofia Lopez", "Role": "Room", "Gender": "F"},
        {"ID": 105, "Name": "Carmen Diaz", "Role": "Room", "Gender": "F"},
        {"ID": 106, "Name": "Elena Torres", "Role": "Room", "Gender": "F"},
        {"ID": 107, "Name": "Isabel Ruiz", "Role": "Room", "Gender": "F"},
        {"ID": 108, "Name": "Lucia Morales", "Role": "Room", "Gender": "F"},
        {"ID": 109, "Name": "Marta Castro", "Role": "Room", "Gender": "F"},
        {"ID": 110, "Name": "Paula Ortiz", "Role": "Room", "Gender": "F"},
        {"ID": 111, "Name": "Raquel Silva", "Role": "Room", "Gender": "F"},
        {"ID": 112, "Name": "Teresa Ramos", "Role": "Room", "Gender": "F"},
        {"ID": 113, "Name": "Vanesa Gil", "Role": "Room", "Gender": "F"},
        {"ID": 114, "Name": "Yolanda Vega", "Role": "Room", "Gender": "F"},
        # Apartments
        {"ID": 201, "Name": "Juana Apartamentos", "Role": "Apartment", "Gender": "F"},
        {"ID": 202, "Name": "Carla Apartamentos", "Role": "Apartment", "Gender": "F"},
    ]
    
    df = pd.DataFrame(staff_list)
    
    # Add constraint columns
    df['Max_Hours'] = 40 # All female
    df['Weekly_Hours_Assigned'] = 0
    df['Days_Off_Assigned'] = 0
    
    df.to_excel(output_file, index=False)
    print(f"Generated {len(staff_list)} staff records in {output_file}")
    print(df.to_string())

if __name__ == "__main__":
    import sys
    filename = "mock_staff_db.xlsx"
    if len(sys.argv) > 1:
        filename = sys.argv[1]
    generate_staff_db(filename)
