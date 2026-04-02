class Student:
    def __init__(self, id, name):
        if not id or not name:
            raise ValueError("Emri dhe id nuk guxojne te jene te zbrazet!")
        if not isinstance(name, str):
            raise TypeError("Emri duhet te jete string")
        if id<0:
            raise ValueError("Id duhet te jete me e madhe se zero")
        self.id = id
        self.name = name
    
    def __str__(self):
        return f"Student ka id: {self.id} dhe emrin: {self.name}"
    

class Course:
    def __init__(self, code, title):
        if not code or not title:
            raise ValueError("Kodi i kursit dhe titulli nuk guxojne te jene te zbrazta!!")
        if not isinstance(title, str):
            raise TypeError("Titulli i kursit duhet te jete string")
        self.code = code
        self.title = title
    
    def __str__(self):
        return f"Kursi ka kodin {self.code} dhe titullin {self.title}"
    

class Enrollment:
    def __init__(self, student_id, course_code):
        if not student_id and not course_code:
            raise ValueError("Id e studentit dhe kodi i kursit nuk ben te jene te zbrazet")
        self.student_id = student_id
        self.course_code = course_code
        self.grade = []
    
    def __str__(self):
        return f"Studenti me id: {self.student_id}, eshte regjistruar ne kursin: {self.course_code}"


student1 = Student(1, "Flandra")
print(student1.__str__())

course1 = Course("001", "title")
print(course1.__str__())

enrollment1 = Enrollment(student1.id, course1.code)
print(enrollment1.__str__())

