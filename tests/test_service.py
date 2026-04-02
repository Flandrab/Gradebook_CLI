import unittest
from gradebook.service import add_student, add_grade, compute_average

class TestGradebookService(unittest.TestCase):

    def setUp(self):
        self.sample_data = {
            "students": [],
            "courses": [{"code": "CS101", "title": "Intro"}],
            "enrollments": []
        }

    
    def test_add_student_success(self):
        
        sid = add_student(self.sample_data, "Flandra")
        self.assertEqual(len(self.sample_data["students"]), 1)
        self.assertEqual(self.sample_data["students"][0]["name"], "Flandra")
        self.assertEqual(sid, 1)

    def test_add_student_fail_empty_name(self):
       
        with self.assertRaises(ValueError):
            add_student(self.sample_data, "")

  
    def test_add_grade_success(self):
    
        self.sample_data["enrollments"].append({
            "student_id": 1, "course_code": "CS101", "grades": []
        })
        add_grade(self.sample_data, 1, "CS101", 90)
        self.assertIn(90, self.sample_data["enrollments"][0]["grades"])

    def test_add_grade_fail_invalid_value(self):
       
        self.sample_data["enrollments"].append({
            "student_id": 1, "course_code": "CS101", "grades": []
        })
        with self.assertRaises(ValueError):
            add_grade(self.sample_data, 1, "CS101", 150)

    
    def test_compute_average_happy_path(self):
        
        self.sample_data["enrollments"].append({
            "student_id": 1, "course_code": "CS101", "grades": [80, 100]
        })
        avg = compute_average(self.sample_data, 1, "CS101")
        self.assertEqual(avg, 90.0)

    def test_compute_average_no_grades(self):
       
        self.sample_data["enrollments"].append({
            "student_id": 1, "course_code": "CS101", "grades": []
        })
        avg = compute_average(self.sample_data, 1, "CS101")
        self.assertEqual(avg, 0)

if __name__ == "__main__":
    unittest.main()