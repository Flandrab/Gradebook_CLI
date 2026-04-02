Gradebook CLI is a system for used managing students, courses and grades with JSON storage.

Setup and Installation

1.Clone the repository:
    git clone <your-repo-url>
    cd gradebook

2.Create a virtual environment:
    python -m venv venv
     On Windows:
        .\venv\Scripts\activate
     On macOS/Linux:
        source venv/bin/activate

3.Initialize sample data:
    Run the seed script to populate the system with data:
        python -m scripts.seed

Usage Examples:
    Adding Records
        Add Student: python main.py add-student --name "Name"
        Add Course: python main.py add-course --code CS101 --title "Course Title"
    Management
        Enrollment: python main.py enroll --sid 1 --code CS101
        Add Grade: python main.py add-grade --sid 1 --code CS101 --grade 95

    Reports
        List Students: python main.py list students
        Calculate GPA: python main.py gpa --sid 1

Running Tests: 
    To run the unit tests for the service logic:
        python -m unittest discover tests

Design Desicions and Limitations:
    -Storage: Used JSON for its simplicity and human-readable format, making it easy to debug the data state.
    -Architecture: Followed a Modular Package structure to separate concerns between Models (data structures), Service (logic), and Storage (I/O).
    -Validation: Implemented Helper Functions to ensure data integrity before any write operations occur.
    -Limitations:
        -The system currently supports only additions (no delete/update functionality).
        -Database is file-based and not suitable for high-concurrency environments.