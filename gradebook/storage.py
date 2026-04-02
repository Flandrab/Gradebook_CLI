import json
import os
import logging


os.makedirs("logs", exist_ok=True)

logging.basicConfig(
    filename='logs/app.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

DEFAULT_PATH = "data/gradebook.json"

def save_data(data, filepath=DEFAULT_PATH):
    
    try:
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4)
        
        
        logging.info(f"Te dhenat u ruan me sukses ne {filepath}")
        print(f"Sukses: Te dhenat u ruan ne {filepath}")

    except Exception as e:
       
        logging.error(f"Gabim gjate ruajtjes ne {filepath}: {e}")
        print(f"Gabim gjate ruajtjes: {e}")

def load_data(filepath=DEFAULT_PATH):

    initial_structure = {
        "students": [],
        "courses": [],
        "enrollments": []
    }

    if not os.path.exists(filepath):
        logging.info(f"Skedari {filepath} nuk u gjet. Po fillohet me strukture te re.")
        return initial_structure

    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)
            logging.info(f"Te dhenat u ngarkuan me sukses nga {filepath}")
            return data
    except (json.JSONDecodeError, FileNotFoundError) as e:
        logging.error(f"Gabim gjate leximit te {filepath}: {e}")
        return initial_structure