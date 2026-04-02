import argparse
import sys
import os 

sys.path.append(os.path.dirname(os.path.abspath(__file__)))


from gradebook.storage import load_data, save_data
import gradebook.service as service
import logging

def main():
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd")


    s = sub.add_parser("add-student")
    s.add_argument("--name", required=True)

    
    c = sub.add_parser("add-course")
    c.add_argument("--code", required=True)
    c.add_argument("--title", required=True)

    
    e = sub.add_parser("enroll")
    e.add_argument("--sid", type=int, required=True)
    e.add_argument("--code", required=True)

    
    g = sub.add_parser("add-grade")
    g.add_argument("--sid", type=int, required=True)
    g.add_argument("--code", required=True)
    g.add_argument("--grade", type=int, required=True)

    
    l = sub.add_parser("list")
    l.add_argument("type", choices=["students", "courses", "enrollments"])

    
    sub.add_parser("avg").add_argument("--sid", type=int, required=True)
    sub.add_parser("gpa").add_argument("--sid", type=int, required=True)

    args = parser.parse_args()
    data = load_data()

    try:
        if args.cmd == "add-student":
            id = service.add_student(data, args.name)
            print(f"Studenti u shtua: {id}")

        elif args.cmd == "add-course":
            service.add_course(data, args.code, args.title)
            print("Kursi u shtua.")

        elif args.cmd == "enroll":
            service.enroll(data, args.sid, args.code)
            print("Studenti u regjistrua.")

        elif args.cmd == "add-grade":
            service.add_grade(data, args.sid, args.code, args.grade)
            print("Nota u shtua.")

        elif args.cmd == "list":
            if args.type == "students":
                for x in service.list_students(data): print(x)
            elif args.type == "courses":
                for x in service.list_courses(data): print(x)
            else:
                for x in data['enrollments']: print(x)

        elif args.cmd == "avg":
            res = service.compute_average(data, args.sid, args.code)
            print(f"Mesatarja: {res}")

        elif args.cmd == "gpa":
            res = service.compute_gpa(data, args.sid)
            print(f"GPA: {res}")

        save_data(data)
    except ValueError as e:
        logging.warning(f"Input i gabuar: {e}") 
        print(f"GABIM: {e}")
    except Exception as e:
        logging.error(f"Error i papritur: {e}") 
        print(f"Ndodhi nje gabim: {e}")
    

if __name__ == "__main__":
    main()