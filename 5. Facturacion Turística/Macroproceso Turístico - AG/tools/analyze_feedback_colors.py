import pandas as pd
import openpyxl
from openpyxl import load_workbook
import sys
import os

def analyze_colors(file_path):
    print(f"Analyzing file: {file_path}")
    if not os.path.exists(file_path):
        print("File not found.")
        return

    try:
        wb = load_workbook(file_path, data_only=True)
        sheet = wb['Enero'] # Assuming 'Enero' is the relevant sheet based on previous context
        
        print(f"Sheet: {sheet.title}")
        
        # Colors (Approximate Hex codes - OpenPyXL returns ARGB)
        # Yellow: FFFF00
        # Green:  00FF00 (or variants)
        # Blue/Celeste: 00FFFF or similar
        
        # Iterate rows
        headers = [cell.value for cell in sheet[1]]
        print(f"Headers: {headers}")
        
        yellow_cases = []
        green_cases = []
        blue_cases = []
        
        for row in sheet.iter_rows(min_row=2):
            # Check color of specific columns or the whole row? 
            # Usually users highlight the cell with the issue (e.g., Bill No or Name)
            # Let's check the 'NUMERO DE FACTURA' column (index likely around 4-5) or match 'OBSERVACION'
            
            # Helper to get cell color
            def get_color(cell):
                if cell.fill and cell.fill.start_color:
                    return cell.fill.start_color.rgb
                return None

            # Get row data
            row_data = {headers[i]: cell.value for i, cell in enumerate(row) if i < len(headers)}
            
            # Check for colors in any cell of the row
            row_colors = [get_color(cell) for cell in row]
            
            # Filter None and '00000000' (Black/Transparent sometimes)
            valid_colors = [c for c in row_colors if c and c != '00000000' and c != 'FFFFFFFF']
            
            if not valid_colors:
                continue

            # Debug: Print all colors found to see what we are missing
            for c in valid_colors:
                 # print(f"Found color: {c} in row {row_data.get('ROOM')}")
                 pass

            # Heuristic for colors
            # Yellow: usually FFFF00 (or close)
            is_yellow = any(str(c).startswith('FFFF00') or str(c) == 'FFFFFF00' for c in valid_colors)
            
            # Green: 92D050 is common Excel bright green, or 00FF00
            is_green = any(str(c).startswith('FF92D050') or str(c).startswith('FF00B050') or str(c).startswith('FF00FF00') for c in valid_colors)
            
            # Blue: 00B0F0 is common Excel cyan, or 00FFFF
            is_blue = any(str(c).startswith('FF00B0F0') or str(c).startswith('FF00FFFF') for c in valid_colors)
            
            # Just capture everything non-yellow to see
            if not is_yellow and valid_colors:
                 print(f"Unknown Color Row: {valid_colors} - {row_data.get('ROOM')} - {row_data.get('HUESPED')}")
                 # Assume these might be the Green/Blue ones
                 if any('00' in str(c) for c in valid_colors): # Green/Blue usually have 00 components
                      # Categorize loosely
                      pass
            
            if is_yellow:
                yellow_cases.append(row_data)
            elif is_green:
                green_cases.append(row_data)
            elif is_blue:
                blue_cases.append(row_data)

        print(f"\n--- YELLOW CASES (Missing Invoice but exists) ---")
        print(f"Found {len(yellow_cases)} cases.")
        for i, case in enumerate(yellow_cases[:3]):
            print(f"Sample {i+1}: Room={case.get('ROOM')}, Guest={case.get('HUESPED')}, Invoice={case.get('NUMERO DE FACTURA')}")

        print(f"\n--- GREEN CASES (Invoice exists but different name) ---")
        print(f"Found {len(green_cases)} cases.")
        for i, case in enumerate(green_cases[:3]):
            print(f"Sample {i+1}: Room={case.get('ROOM')}, Guest={case.get('HUESPED')}, Invoice={case.get('NUMERO DE FACTURA')}")

        print(f"\n--- BLUE CASES (Company/Group Invoice) ---")
        print(f"Found {len(blue_cases)} cases.")
        for i, case in enumerate(blue_cases[:3]):
            print(f"Sample {i+1}: Room={case.get('ROOM')}, Guest={case.get('HUESPED')}, Invoice={case.get('NUMERO DE FACTURA')}")

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    analyze_colors("/Volumes/deathstar/Development/Comversa/Quick Wins/5. Facturacion Turística/Macroproceso Turístico - AG/input/Consolidated_Report_January_2026 09-02-2026.xlsx")
