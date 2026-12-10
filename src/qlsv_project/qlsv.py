import argparse
import pickle
import time
from datetime import date
from pathlib import Path

from automated_test import add_1m_students, get_search_time
from binary_tree import build_tree
from dbquery import (
    CLASS_HEADER,
    SEPARATOR,
    STUDENT_HEADER,
    TEACHER_HEADER,
    DBQuery,
)
from entity import Class, Student, Teacher

dbQuery = DBQuery()


def main():
    initilise_file()

    parser = argparse.ArgumentParser(description="CLI student manager tool")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # Test
    p_test = subparsers.add_parser("test")
    test_sub = p_test.add_subparsers(dest="test_command", required=True)

    test_sub.add_parser("create_1m_students")
    test_sub.add_parser("find_id_bt")
    p_search_time = test_sub.add_parser("get_search_time")
    p_search_time.add_argument("--id", type=int, required=True)

    # Binary Tree
    p_index = subparsers.add_parser("create_index")
    p_index.add_argument("--table", type=str, required=True)
    p_index.add_argument("--column", type=str, required=True)

    p_search = subparsers.add_parser("search_index")
    p_search.add_argument("--table", required=True)
    p_search.add_argument("--column", required=True)
    p_search.add_argument("--value", required=True)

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
        case "test":
            match args.test_command:
                case "create_1m_students":
                    add_1m_students()
                case "get_search_time":
                    get_search_time(args.id)

        case "create_index":
            create_index(args.table, args.column)
        case "search_index":
            search_index(args.table, args.column, args.value)

        case "list_class":
            list_class()
        case "list_student":
            if args.class_id is None:
                list_student()
            else:
                list_student_in_class(args.class_id)
            if args.class_id is None:
                list_student()
            else:
                list_student_in_class(args.class_id)
        case "list_teacher":
            list_teacher()

        case "add_class":
            add_class(args.id, args.class_name)
        case "edit_class":
            edit_class(args.id, args.class_name)
        case "remove_class":
            remove_class(args.id)

        case "add_student":
            add_student(
                args.id,
                args.student_name,
                args.birthday,
                args.phone_number,
                args.class_id,
            )
        case "edit_student":
            edit_student(
                args.id,
                args.student_name,
                args.birthday,
                args.phone_number,
                args.class_id,
            )
        case "remove_student":
            remove_student(args.id)

        case "add_teacher":
            add_teacher(
                args.id,
                args.teacher_name,
                args.birthday,
                args.phone_number,
                args.head_of_class_id,
            )
        case "edit_teacher":
            edit_teacher(
                args.id,
                args.teacher_name,
                args.birthday,
                args.phone_number,
                args.head_of_class_id,
            )
        case "remove_teacher":
            remove_teacher(args.id)


def create_index(table_name, column_name):
    rows = dbQuery.from_(table_name).get()
    pair = [[r[column_name.lower()], r] for r in rows]
    tree = build_tree(pair, 0, len(pair))
    with open(f"{table_name.lower()}.{column_name.lower()}.index", "wb") as f:
        pickle.dump(tree, f)


def search_index(table, column, value):
    # start = time.perf_counter()
    path = Path(f"{table.lower()}.{column.lower()}.index")
    if not path.exists():
        print("No indexes has been created for this table and column yet")
        return
    with open(path, "rb") as f:
        tree = pickle.load(f)

    start = time.perf_counter()
    pair = tree.search(value)
    elapsed = time.perf_counter() - start

    if pair is None:
        print("Not found")
        return
    print(pair)
    print(f"{elapsed:.8f}")


def display(data):
    for row in data:
        print(SEPARATOR.join(str(v) for v in row.values()))


def list_class():
    classes = dbQuery.from_("class").get()
    print(CLASS_HEADER)
    display(classes)


def list_student():
    students = dbQuery.from_("student").get()
    print(STUDENT_HEADER)
    display(students)


def list_student_in_class(class_id):
    if not id_exist(class_id, "class"):
        print("This ID doesn't exists")
        return

    students = (
        dbQuery.from_("student")
        .select(["id", "name", "birthday", "phone no."])
        .where("class_id", class_id)
        .get()
    )
    header = STUDENT_HEADER.split(SEPARATOR)[:4]
    print(SEPARATOR.join(header))
    display(students)


def list_teacher():
    teachers = dbQuery.from_("teacher").get()
    print(TEACHER_HEADER)
    display(teachers)


def id_exist(id, entity):
    rows = dbQuery.select("id").where("id", id).from_(entity).get()
    return len(rows) > 0


# == CLASS ===
def add_class(id, name):
    if id_exist(id, "class"):
        print("This ID already exists")
        return

    c = Class(id, name)
    dbQuery.insert("class", c)


def edit_class(id, class_name):
    if not id_exist(id, "class"):
        print("This ID doesn't exists")
        return

    c = Class(id, class_name)
    dbQuery.where("id", id).update("class", c)


def remove_class(id):
    if not id_exist(id, "class"):
        print("This ID doesn't exist")
        return
    if dbQuery.from_("student").where("class_id", id).get():  # at least one student
        print("Class can't be removed because a student is enrolled here")
        return
    if dbQuery.from_("teacher").where("h.o.c", id).get():
        print("Class can't be removed because it has a head teacher")
        return

    dbQuery.where("id", id).delete("class")


# == STUDENT ===
def add_student(id, student_name, bd, phone_no, cls_id):
    if id_exist(id, "student"):
        print("This STUDENT ID already exists")
        return
    if not id_exist(cls_id, "class"):
        print("This CLASS ID doesn't exist")
        return

    s = Student(id, student_name, bd, phone_no, cls_id)
    dbQuery.insert("student", s)


def edit_student(id, student_name, bd, phone_no, cls_id):
    if not id_exist(id, "student"):
        print("This STUDENT ID doesn't exists")
        return
    if cls_id is not None and not id_exist(cls_id, "class"):
        print("This CLASS ID doesn't exists")
        return

    s = dbQuery.from_("student").where("id", id).get()[0]
    headers = STUDENT_HEADER.lower().split(SEPARATOR)
    para = [id, student_name, bd, phone_no, cls_id]
    d_para = dict(zip(headers, para))

    for col, value in d_para.items():
        if value is not None:
            s[col] = value

    student = Student(
        int(s["id"]),
        s["name"],
        s["birthday"],
        s["phone no."],
        int(s["class_id"]),
    )
    dbQuery.where("id", id).update("student", student)


def remove_student(id):
    if not id_exist(id, "student"):
        print("This ID doesn't exist")
        return

    dbQuery.where("id", id).delete("student")


# == TEACHER ===
def add_teacher(id, teacher_name, bd, phone_no, hoc_id):
    if id_exist(id, "teacher"):
        print("This TEACHER ID already exists")
        return
    if not id_exist(hoc_id, "class"):
        print("This CLASS ID doesn't exists")
        return
    if dbQuery.where("h.o.c", hoc_id).from_("teacher").get():
        print(f"Class {hoc_id} already has a head teacher")
        return

    t = Teacher(id, teacher_name, bd, phone_no, hoc_id)
    dbQuery.insert("teacher", t)


def edit_teacher(id, teacher_name, bd, phone_no, hoc_id):
    if not id_exist(id, "teacher"):
        print("This TEACHER ID doesn't exists")
        return
    if hoc_id is not None:
        if not id_exist(hoc_id, "class"):
            print("This CLASS ID doesn't exist")
            return

        heads = dbQuery.select("id").where("h.o.c", hoc_id).from_("teacher").get()

        if any(row["id"] != str(id) for row in heads):
            print(f"Class {hoc_id} already has a head teacher")
            return

    t = dbQuery.from_("teacher").where("id", id).get()[0]
    headers = TEACHER_HEADER.lower().split(SEPARATOR)
    para = [id, teacher_name, bd, phone_no, hoc_id]
    d_para = dict(zip(headers, para))

    for col, value in d_para.items():
        if value is not None:
            t[col] = value

    teacher = Teacher(
        int(t["id"]),
        t["name"],
        t["birthday"],
        t["phone no."],
        int(t["h.o.c"]),
    )
    dbQuery.where("id", id).update("teacher", teacher)


def remove_teacher(id):
    if not id_exist(id, "teacher"):
        print("This ID doesn't exist")
        return

    dbQuery.where("id", id).delete("teacher")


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
