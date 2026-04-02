
from .models import Student, Course, Enrollment
from .validation import is_empty, parse_grade, is_id

def add_student(data, name):
   
    is_empty(name, "Emri")
    
   
    new_id = max([s['id'] for s in data['students']], default=0) + 1
    
    
    student = Student(new_id, name)
    
    
    data['students'].append(student.__dict__)
    return new_id

def add_course(data, code, title):
    is_empty(code, "Kodi i kursit")
    is_empty(title, "Titulli i kursit")
    
    course = Course(code, title)
    data['courses'].append(course.__dict__)

def enroll(data, student_id, course_code):
  
    is_id(student_id)
    is_empty(course_code, "Kodi i kursit")

    student_exists = any(s['id'] == student_id for s in data['students'])
    course_exists = any(c['code'] == course_code for c in data['courses'])

    if student_exists and course_exists: 
        already_enrolled = any(e['student_id'] == student_id and e['course_code'] == course_code 
                               for e in data['enrollments'])
        if already_enrolled:
            raise ValueError(f"Studenti {student_id} eshte i regjistruar nje here ne {course_code}!")

        enrollment = Enrollment(student_id, course_code)
        data['enrollments'].append(enrollment.__dict__)
    else:
        raise ValueError("Studenti apo kursi nuk ekziston!")

def add_grade(data, student_id, course_code, grade):
    
    from .validation import parse_grade, is_id
    is_id(student_id)
    g_val = parse_grade(grade)
    
    for e in data['enrollments']:
        if e['student_id'] == student_id and e['course_code'] == course_code:
            
            e['grades'].append(g_val)
            return
            
    raise ValueError(f"Regjistrimi per studentin {student_id} ne kursin {course_code} nuk u gjet!")



def list_students(data):
    return sorted(data['students'], key=lambda s: s['name'])

def list_courses(data):
    return sorted(data['courses'], key=lambda c: c['code'])

def list_enrollments(data):
  
    return sorted(data['enrollments'], key=lambda e: e['student_id'])



def compute_average(data, student_id, course_code):
    for e in data['enrollments']:
        if e['student_id'] == student_id and e['course_code'] == course_code:
            grades = e['grades']
            return sum(grades) / len(grades) if grades else 0
    return 0

def compute_gpa(data, student_id):
    
    subject_averages = [
        sum(e['grades']) / len(e['grades']) 
        for e in data['enrollments'] 
        if e['student_id'] == student_id and e['grades']
    ]
    
    if not subject_averages:
        return 0
        
    return sum(subject_averages) / len(subject_averages)