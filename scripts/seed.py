import os
import json
from gradebook.storage import save_data

def seed():
    sample_data = {
        "students": [
            {"id": 1, "name": "Flandra"},
            {"id": 2, "name": "Erisa"}
        ],
        "courses": [
            {"code": "CS101", "title": "Hyrje ne Python Programming"},
            {"code": "CS102", "title": "Machine Learning"}
        ],
        "enrollments": [
            {"student_id": 1, "course_code": "CS101", "grades": [95, 88]},
            {"student_id": 2, "course_code": "CS101", "grades": [75]},
            {"student_id": 1, "course_code": "CS102", "grades": [90]}
        ]
    }
    
    save_data(sample_data)
    print("Sukses: Skedari gradebook.json u mbush me te dhena .")

if __name__ == "__main__":
    seed()