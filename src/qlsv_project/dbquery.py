from pathlib import Path


CLASS_FILE = "Class.txt"
STUDENT_FILE = "Student.txt"
TEACHER_FILE = "Teacher.txt"

CLASS_PATH = Path(CLASS_FILE)
STUDENT_PATH = Path(STUDENT_FILE)
TEACHER_PATH = Path(TEACHER_FILE)

CLASS_HEADER = "ID | Name"
STUDENT_HEADER = "ID | Name | Birthday | Phone No. | Class_ID"
TEACHER_HEADER = "ID | Name | Birthday | Phone No. | H.O.C"

SEPARATOR = " | "


class DBQuery:
    def __init__(self):
        self._column_name = []
        self._condition = ""
        self._condition_value = None
        self._entity = ""
        self._entity_header = ""

    def get(self):
        self._column_name = [c.lower() for c in self._column_name]
        self._condition = self._condition.lower()
        self._condition_value = str(self._condition_value)
        self._entity_header = self._entity_header.lower()

        # get entity and print  columns for entity match condition
        # default condition and columns
        lines = Path(self._entity).read_text(encoding="utf-8").splitlines()
        headers = self._entity_header.lower().split(SEPARATOR)
        match = []  # result

        def condition(str_line):
            if not self._condition:  # if empty
                return True

            line = str_line.split(SEPARATOR)  # list
            return (
                line[headers.index(self._condition)] == self._condition_value
            )  # Ex: line[1] ("Class ID") == "1"

        def return_column(str_line):
            line = str_line.split(SEPARATOR)
            if not self._column_name:
                return line  # return every value

            col_pos = [
                headers.index(c) for c in self._column_name
            ]  # Position of wanted columns
            value = [line[p] for p in col_pos]  # get the values

            return value

        # goes through each line
        for line in lines[1:]:
            if not line:
                continue

            if condition(line):  # Condition met
                match.append(return_column(line))

        return match

    def where(self, col_name: str, value: int):  # Condition to return
        self._condition = col_name
        self._condition_value = value

        return self

    def select(self, col_names: list):  # Tell what to return
        self._column_name = col_names

        return self

    def from_(self, table_name: str):  # Which entity
        if table_name.lower() == "student":
            self._entity = STUDENT_FILE
            self._entity_header = STUDENT_HEADER

        elif table_name.lower() == "class":
            self._entity = CLASS_FILE
            self._entity_header = CLASS_HEADER

        elif table_name.lower() == "teacher":
            self._entity = TEACHER_FILE
            self._entity_header = TEACHER_HEADER

        return self

    def insert(self, table_name: str, data):
        return self

    def update(self, table_name: str, data):
        return self

    def delete(self, table_name: str):
        return self


# dbQuery.select([‘id',’name']).where(‘class_id', 1).from(‘student').get()
