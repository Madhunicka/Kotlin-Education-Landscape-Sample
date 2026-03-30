import csv
import json
import os

def process_data(input_file="official_courses.csv", output_file="processed_landscape_data.json"):
    """
    Processes the raw CSV research data into a clean JSON for the dashboard.
    """
    script_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(script_dir)
    input_path = os.path.join(project_root, "data", input_file)
    output_path = os.path.join(project_root, "data", output_file)

    if not os.path.exists(input_path):
        print(f"[ERROR] Raw data not found at {input_path}")
        return

    data = []
    
    # Read Official Courses
    with open(input_path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
           
            if row.get("Focus Area"):
                row["Focus Area"] = row["Focus Area"].replace(";", ",")
                
            data.append(row)
            
    # Read Manual Courses if they exist
    manual_path = os.path.join(project_root, "data", "manual_courses.csv")
    if os.path.exists(manual_path):
        with open(manual_path, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                if row.get("Focus Area"):
                    row["Focus Area"] = row["Focus Area"].replace(";", ",")
                data.append(row)

    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4)
        
    print(f"[SUCCESS] Processed {len(data)} entries to {output_path}")

if __name__ == "__main__":
    process_data()
