import argparse
from entity import Class, Student, Teacher
from pathlib import Path
from datetime import date


# ENTITIES_DIR = Path("../entities")
CLASS_FILE = "Class.txt"
STUDENT_FILE = "Student.txt"
TEACHER_FILE = "Teacher.txt"

CLASS_PATH = Path(CLASS_FILE)
STUDENT_PATH = Path(STUDENT_FILE)
TEACHER_PATH = Path(TEACHER_FILE)

CLASS_HEADER = "ID | Class Name"
STUDENT_HEADER = "ID | Student Name | Birthday | Phone No. | Class_ID"
TEACHER_HEADER = "ID | Teacher Name | Birthday | Phone No. | H.O.C"

SEPARATOR = " | "


def main():
    initilise_file()

    parser = argparse.ArgumentParser(description="CLI student manager tool")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # Listing
    subparsers.add_parser("list_class")
    subparsers.add_parser("list_teacher")

    p_list_student = subparsers.add_parser("list_student")
    p_list_student.add_argument("--class_id", type=int)

    # Class
    p_add_class = subparsers.add_parser("add_class")
    p_add_class.add_argument("--id", type=int, required=True)
    p_add_class.add_argument("--class_name", type=str, required=True)

    p_edit_class = subparsers.add_parser("edit_class")
    p_edit_class.add_argument("--id", type=int, required=True)
    p_edit_class.add_argument("--class_name", type=str, required=True)

    p_remove_class = subparsers.add_parser("remove_class")
    p_remove_class.add_argument("--id", type=int, required=True)

    # Student
    p_add_student = subparsers.add_parser("add_student")
    p_add_student.add_argument("--id", type=int, required=True)
    p_add_student.add_argument("--student_name", type=str, required=True)
    p_add_student.add_argument("--birthday", type=date.fromisoformat, required=True)
    p_add_student.add_argument("--phone_number", type=str, required=True)
    p_add_student.add_argument("--class_id", type=int, required=True)

    p_edit_student = subparsers.add_parser("edit_student")
    p_edit_student.add_argument("--id", type=int, required=True)
    p_edit_student.add_argument("--student_name", type=str)
    p_edit_student.add_argument("--birthday", type=date.fromisoformat)
    p_edit_student.add_argument("--phone_number", type=str)
    p_edit_student.add_argument("--class_id", type=int)

    p_remove_student = subparsers.add_parser("remove_student")
    p_remove_student.add_argument("--id", type=int, required=True)

    # Teacher
    p_add_teacher = subparsers.add_parser("add_teacher")
    p_add_teacher.add_argument("--id", type=int, required=True)
    p_add_teacher.add_argument("--teacher_name", type=str, required=True)
    p_add_teacher.add_argument("--birthday", type=date.fromisoformat, required=True)
    p_add_teacher.add_argument("--phone_number", type=str, required=True)
    p_add_teacher.add_argument("--head_of_class_id", type=int, required=True)

    p_edit_teacher = subparsers.add_parser("edit_teacher")
    p_edit_teacher.add_argument("--id", type=int, required=True)
    p_edit_teacher.add_argument("--teacher_name", type=str)
    p_edit_teacher.add_argument("--birthday", type=date.fromisoformat)
    p_edit_teacher.add_argument("--phone_number", type=str)
    p_edit_teacher.add_argument("--head_of_class_id", type=int)

    p_remove_teacher = subparsers.add_parser("remove_teacher")
    p_remove_teacher.add_argument("--id", type=int, required=True)

    args = parser.parse_args()

    match args.command:
        case "list_class":
            load_classes()
            list_class()
        case "list_student":
            load_students()
            load_classes()
            if args.class_id is None:
                list_student()
            else:
                list_student_in_class(args.class_id)
        case "list_teacher":
            load_teachers()
            list_teacher()

        case "add_class":
            load_classes()
            add_class(args.id, args.class_name)
        case "edit_class":
            load_classes()
            edit_class(args.id, args.class_name)
        case "remove_class":
            load_classes()
            remove_class(args.id)

        case "add_student":
            load_classes()
            load_students()
            add_student(
                args.id,
                args.student_name,
                args.birthday,
                args.phone_number,
                args.class_id,
            )
        case "edit_student":
            load_classes()
            load_students()
            edit_student(
                args.id,
                args.student_name,
                args.birthday,
                args.phone_number,
                args.class_id,
            )
        case "remove_student":
            load_students()
            remove_student(args.id)

        case "add_teacher":
            load_classes()
            load_teachers()
            add_teacher(
                args.id,
                args.teacher_name,
                args.birthday,
                args.phone_number,
                args.head_of_class_id,
            )
        case "edit_teacher":
            load_classes()
            load_teachers()
            edit_teacher(
                args.id,
                args.teacher_name,
                args.birthday,
                args.phone_number,
                args.head_of_class_id,
            )
        case "remove_teacher":
            load_teachers()
            remove_teacher(args.id)


def list_class():
    if not classes:  # empty
        print("No classes yet")
        return

    print(CLASS_HEADER)
    for c in classes:
        print(c.id, c.name, sep=SEPARATOR)


def list_student():
    if not students:  # empty
        print("No students yet")
        return

    print(STUDENT_HEADER)
    for s in students:
        print(s.id, s.name, s.birthday, s.phone_number, s.class_id, sep=SEPARATOR)


def list_student_in_class(class_id):
    class_name = next((c.name for c in classes if c.id == class_id), None)
    if class_name is None:
        print(f"Class {class_id} does not exist")
        return

    enrolled_student = []

    for s in students:
        if s.class_id == class_id:
            enrolled_student.append(s)

    if not enrolled_student:  # empty
        print(f"No student enrolled in {class_name}, ID: {class_id}")
        return

    print(STUDENT_HEADER[:32])  # Skip class_id header
    for s in enrolled_student:
        print(s.id, s.name, s.birthday, s.phone_number, sep=SEPARATOR)


def list_teacher():
    if not teachers:  # empty
        print("No teachers yet")
        return

    print(TEACHER_HEADER)
    for t in teachers:
        print(
            t.id, t.name, t.birthday, t.phone_number, t.head_of_class_id, sep=SEPARATOR
        )


def id_exist(id, entity):
    return any(e.id == id for e in entity)


# === CLASS ===
classes = []  # List of class entities


def load_classes():
    lines = CLASS_PATH.read_text(encoding="utf-8").splitlines()

    for i in range(1, len(lines)):
        id, name = lines[i].split(SEPARATOR)
        c = Class(int(id), name)
        classes.append(c)


def add_class(id, name):
    if id_exist(id, classes):
        print(f"The ID {id} already existed")
        return

    # create class
    c = Class(id, name)
    classes.append(c)

    # store class
    with open(CLASS_FILE, "a", encoding="utf-8") as f:
        f.write(SEPARATOR.join([str(c.id), c.name]) + "\n")


def edit_class(id, new_name):
    if not id_exist(id, classes):
        print(f"Class ID {id} does not exist")
        return

    # Edit the entity list
    for c in classes:
        if c.id == id:
            c.name = new_name
            break

    # Rewrite the entire file
    with open(CLASS_FILE, "w", encoding="utf-8") as f:  # Blank page
        f.write(CLASS_HEADER + "\n")
        for c in classes:
            f.write(SEPARATOR.join([str(c.id), c.name]) + "\n")


def remove_class(id):
    if not id_exist(id, classes):
        print(f"ID {id} does not exist")
        return

    # Edit the entity list
    for c in classes:
        if c.id == id:
            classes.remove(c)
            break

    # Rewrite the entire file
    with open(CLASS_FILE, "w", encoding="utf-8") as f:  # Blank page
        f.write(CLASS_HEADER + "\n")
        for c in classes:
            f.write(SEPARATOR.join([str(c.id), c.name]) + "\n")


# === STUDENT ===
students = []  # List of student entities


def load_students():
    lines = STUDENT_PATH.read_text(encoding="utf-8").splitlines()

    for i in range(1, len(lines)):
        id, name, bd, phone_no, cls_id = lines[i].split(SEPARATOR)
        s = Student(int(id), name, date.fromisoformat(bd), phone_no, int(cls_id))
        students.append(s)


def add_student(id, name, bd, phone_no, cls_id):
    if id_exist(id, students):
        print(f"The ID {id} already existed")
        return

    if not id_exist(cls_id, classes):
        print(f"Class {cls_id} doesn't exist")
        return

    s = Student(id, name, bd, phone_no, cls_id)
    students.append(s)

    # store class
    with open(STUDENT_FILE, "a", encoding="utf-8") as f:
        f.write(
            SEPARATOR.join(
                [
                    str(s.id),
                    s.name,
                    s.birthday.isoformat(),
                    str(s.phone_number),
                    str(s.class_id),
                ]
            )
            + "\n"
        )


def edit_student(id, new_name=None, new_bd=None, new_phone_no=None, new_cls_id=None):
    if not id_exist(id, students):
        print(f"The student ID {id} does not exist")
        return

    if new_cls_id is not None and not id_exist(new_cls_id, classes):
        print(f"Class {new_cls_id} doesn't exist")
        return

    # Edit the entity list
    for s in students:
        if s.id == id:
            if new_name != None:
                s.name = new_name
            if new_bd != None:
                s.birthday = new_bd
            if new_phone_no != None:
                s.phone_number = new_phone_no
            if new_cls_id != None:
                s.class_id = new_cls_id

            break

    # Rewrite the entire file
    with open(STUDENT_FILE, "w", encoding="utf-8") as f:  # Blank page
        f.write(STUDENT_HEADER + "\n")
        for s in students:
            f.write(
                SEPARATOR.join(
                    [
                        str(s.id),
                        s.name,
                        s.birthday.isoformat(),
                        str(s.phone_number),
                        str(s.class_id),
                    ]
                )
                + "\n"
            )


def remove_student(id):
    if not id_exist(id, students):
        print(f"ID {id} does not exist")
        return

    # Edit the entity list
    for s in students:
        if s.id == id:
            students.remove(s)
            break

    # Rewrite the entire file
    with open(STUDENT_FILE, "w", encoding="utf-8") as f:  # Blank page
        f.write(STUDENT_HEADER + "\n")
        for s in students:
            f.write(
                SEPARATOR.join(
                    [
                        str(s.id),
                        s.name,
                        s.birthday.isoformat(),
                        str(s.phone_number),
                        str(s.class_id),
                    ]
                )
                + "\n"
            )


# === TEACHER ===
teachers = []  # List of teachers entities


def hoc_exist(id):
    return any(t.head_of_class_id == id for t in teachers)


def load_teachers():
    lines = TEACHER_PATH.read_text(encoding="utf-8").splitlines()

    for i in range(1, len(lines)):
        id, name, bd, phone_no, hoc_id = lines[i].split(SEPARATOR)
        t = Teacher(int(id), name, date.fromisoformat(bd), phone_no, int(hoc_id))
        teachers.append(t)


def add_teacher(id, name, bd, phone_no, hoc_id):
    if id_exist(id, teachers):
        print(f"The ID {id} already existed")
        return

    if not id_exist(hoc_id, classes):
        print(f"Class {hoc_id} doesn't exist")
        return

    if hoc_exist(hoc_id):
        print(f"Class {hoc_id} already has a teacher")
        return

    t = Teacher(id, name, bd, phone_no, hoc_id)
    teachers.append(t)

    # store class
    with open(TEACHER_FILE, "a", encoding="utf-8") as f:
        f.write(
            SEPARATOR.join(
                [
                    str(t.id),
                    t.name,
                    t.birthday.isoformat(),
                    str(t.phone_number),
                    str(t.head_of_class_id),
                ]
            )
            + "\n"
        )


def edit_teacher(id, new_name=None, new_bd=None, new_phone_no=None, new_hoc_id=None):
    if not id_exist(id, teachers):
        print(f"The teacher ID {id} doesn't exist")
        return

    if new_hoc_id is not None:
        if not id_exist(new_hoc_id, classes):
            print(f"Class {new_hoc_id} doesn't exist")
            return

        if any(t.head_of_class_id == new_hoc_id and t.id != id for t in teachers):
            print(f"Class {new_hoc_id} already has a teacher")
            return

    # Edit the entity list
    for t in teachers:
        if t.id == id:
            if new_name != None:
                t.name = new_name
            if new_bd != None:
                t.birthday = new_bd
            if new_phone_no != None:
                t.phone_number = new_phone_no
            if new_hoc_id != None:
                t.head_of_class_id = new_hoc_id

            break

    # Rewrite the entire file
    with open(TEACHER_FILE, "w", encoding="utf-8") as f:  # Blank page
        f.write(TEACHER_HEADER + "\n")
        for t in teachers:
            f.write(
                SEPARATOR.join(
                    [
                        str(t.id),
                        t.name,
                        t.birthday.isoformat(),
                        str(t.phone_number),
                        str(t.head_of_class_id),
                    ]
                )
                + "\n"
            )


def remove_teacher(id):
    if not id_exist(id, teachers):
        print(f"The teacher ID {id} does not exist")
        return

    # Edit the entity list
    for t in teachers:
        if t.id == id:
            teachers.remove(t)
            break

    # Rewrite the entire file
    with open(TEACHER_FILE, "w", encoding="utf-8") as f:  # Blank page
        f.write(TEACHER_HEADER + "\n")
        for t in teachers:
            f.write(
                SEPARATOR.join(
                    [
                        str(t.id),
                        t.name,
                        t.birthday.isoformat(),
                        str(t.phone_number),
                        str(t.head_of_class_id),
                    ]
                )
                + "\n"
            )


# === INITIALISATION ===
def initilise_file():
    files = {
        "Class.txt": CLASS_HEADER,
        "Student.txt": STUDENT_HEADER,
        "Teacher.txt": TEACHER_HEADER,
    }

    for name, header in files.items():
        path = Path(name)
        if not path.is_file():
            with open(name, "w", encoding="utf-8") as f:
                f.write(header + "\n")


if __name__ == "__main__":
    main()
