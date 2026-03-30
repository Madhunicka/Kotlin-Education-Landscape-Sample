"""
Fetches real university data directly from the JetBrains kotlin-web-site GitHub repository.
Source: https://raw.githubusercontent.com/JetBrains/kotlin-web-site/master/data/universities.yml
This is the same data powering https://kotlinlang.org/education/courses/
"""

import requests
import csv
import os
import re

GITHUB_YML_URL = "https://raw.githubusercontent.com/JetBrains/kotlin-web-site/master/data/universities.yml"


def infer_focus(course_name, uni_name=""):
    """Infer focus area from course name keywords."""
    text = (course_name + " " + uni_name).lower()
    if any(k in text for k in ["android", "mobile", "app dev", "smartphone"]):
        return "Android development"
    if any(k in text for k in ["kotlin multiplatform", "kmp", "cross-platform"]):
        return "KMP"
    if any(k in text for k in ["ktor", "backend", "server", "web tech", "web app"]):
        return "Backend with Ktor"
    if any(k in text for k in ["coroutine", "concurren", "parallel", "concurrent"]):
        return "Coroutines"
    if any(k in text for k in ["functional", "lambda", "higher-order"]):
        return "Functional programming"
    if any(k in text for k in ["jvm", "compiler", "bytecode", "jvm internals"]):
        return "JVM Internals"
    if any(k in text for k in ["data struct", "algorithm"]):
        return "Data Structures"
    if any(k in text for k in ["spring", "hibernate"]):
        return "Spring Boot"
    if any(k in text for k in ["programming language", "comparative lang", "modern lang"]):
        return "Modern Languages"
    return "Computer Science"


def infer_level(course_name):
    """Infer academic level from course name."""
    text = course_name.lower()
    if any(k in text for k in ["master", "graduate", "phd", "advanced", "ms ", "msc"]):
        return "Graduate"
    if any(k in text for k in ["bachelor", "undergrad", "intro", "101", "1st year", "first year"]):
        return "Undergraduate"
   
    nums = re.findall(r'\b(\d{3,4})\b', course_name)
    if nums:
        n = int(nums[0])
        if n >= 400:
            return "Graduate"
        return "Undergraduate"
    return "Undergraduate"


def infer_platform(url):
    """Infer the hosting platform from the URL domain."""
    url_lower = url.lower()
    if 'coursera.org' in url_lower: return "Coursera"
    if 'udemy.com' in url_lower: return "Udemy"
    if 'edx.org' in url_lower: return "edX"
    if 'stepik.org' in url_lower: return "Stepik"
    if 'github.com' in url_lower or 'github.io' in url_lower: return "GitHub"
    if 'drive.google.com' in url_lower or 'docs.google.com' in url_lower: return "Google Drive"
    if '.edu' in url_lower or '.ac.uk' in url_lower or '.edu.' in url_lower: return "University Portal"
    return "Direct Website"

def infer_price(url):
    """Infer the price model based on the URL domain."""
    url_lower = url.lower()
   
    if any(domain in url_lower for domain in ['github.com', 'github.io', 'drive.google.com', 'docs.google.com']):
        return "Free"
   
    if 'stepik.org' in url_lower:
        return "Free" 
    if any(domain in url_lower for domain in ['coursera.org', 'udemy.com', 'edx.org']):
        return "Paid (MOOC)"
   
    return "Paid (Tuition)"

def parse_yml_text(yml_text):
    """Parse universities.yml into a list of dicts using regex (no PyYAML needed)."""
    entries = []
   
    blocks = re.split(r'\n(?=- title:)', yml_text.strip())
    for block in blocks:
        uni_match = re.search(r'title:\s*(.+)', block)
        loc_match = re.search(r'location:\s*(.+)', block)
        course_match = re.search(r'- name:\s*[\'"]?(.+?)[\'"]?\s*\n', block)
        url_match = re.search(r'url:\s*(\S+)', block)
        lat_match = re.search(r'lat:\s*([-\d.]+)', block)
        lng_match = re.search(r'lng:\s*([-\d.]+)', block)

        if not uni_match or not course_match:
            continue

        uni = uni_match.group(1).strip().strip("'\"")
        loc = loc_match.group(1).strip() if loc_match else "Global"
        course = course_match.group(1).strip().strip("'\"")
        url = url_match.group(1).strip() if url_match else ""
        if url.startswith('/'):
            url = "https://kotlinlang.org" + url

        
        parts = loc.split(",")
        country = parts[-1].strip() if len(parts) > 1 else loc

        lat = float(lat_match.group(1)) if lat_match else None
        lng = float(lng_match.group(1)) if lng_match else None

       
        region = derive_region(country, lat, lng)

        entries.append({
            "University": uni,
            "Course Title": course,
            "Focus Area": infer_focus(course, uni),
            "Level": infer_level(course),
            "Location": loc,
            "Country": country,
            "Region": region,
            "Category": "Academic",
            "Platform": infer_platform(url),
            "Source": "Official Kotlin Site",
            "Latitude": lat if lat is not None else "",
            "Longitude": lng if lng is not None else "",
            "Links": url,
            "Description": f"Official course listing from JetBrains universities.yml"
        })
    return entries


def derive_region(country, lat=None, lng=None):
    """Map country to a broad region."""
    eu = {"UK", "Germany", "France", "Italy", "Spain", "Netherlands", "Belgium",
          "Switzerland", "Austria", "Sweden", "Finland", "Denmark", "Norway",
          "Poland", "Czech Republic", "Romania", "Portugal", "Hungary", "Slovakia",
          "Estonia", "Latvia", "Lithuania", "Slovenia", "Serbia", "Croatia",
          "Bulgaria", "Greece", "Ireland", "Scotland", "Montenegro", "Kosovo"}
    asia = {"India", "China", "Japan", "South Korea", "Singapore", "Taiwan",
            "Thailand", "Indonesia", "Malaysia", "Bangladesh", "Pakistan",
            "Kazakhstan", "Saudi Arabia", "Qatar", "UAE", "Israel", "Iran",
            "Turkey", "Lebanon", "Jordan", "Iraq", "Azerbaijan", "Georgia"}
    latam = {"Brazil", "Colombia", "Chile", "Argentina", "Mexico", "Peru",
              "Martinique", "Bolivia", "Ecuador"}
    africa = {"South Africa", "Nigeria"}
    oceania = {"Australia", "New Zealand"}
    russia = {"Russia", "Belarus", "Ukraine"}
    north_am = {"US", "USA", "Canada"}

    c = country.strip()
    if c in north_am or c in {"United States"}:
        return "North America"
    if c in eu:
        return "Europe"
    if c in asia:
        return "Asia"
    if c in latam:
        return "Latin America"
    if c in africa:
        return "Africa"
    if c in oceania:
        return "Oceania"
    if c in russia:
        return "Eastern Europe / Russia"
    return "Other"


def scrape_official_courses(output_file="official_courses.csv"):
    script_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(script_dir)
    output_path = os.path.join(project_root, "data", output_file)
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    print(f"Fetching official university data from GitHub...")
    try:
        response = requests.get(GITHUB_YML_URL, timeout=20)
        response.raise_for_status()
        yml_text = response.text
        print(f"[SUCCESS] Downloaded {len(yml_text)} bytes of YAML data.")
    except Exception as e:
        print(f"[ERROR] Could not fetch data: {e}")
        return

    data = parse_yml_text(yml_text)
    print(f"[SUCCESS] Parsed {len(data)} university entries.")

    if not data:
        print("[ERROR] No entries parsed. Aborting.")
        return

    with open(output_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=data[0].keys())
        writer.writeheader()
        writer.writerows(data)

    print(f"[SUCCESS] Saved {len(data)} official entries to {output_path}")
    return data


if __name__ == "__main__":
    scrape_official_courses()
