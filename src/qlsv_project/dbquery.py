import pickle
from dataclasses import asdict
from pathlib import Path

from binary_tree import build_tree

CLASS_FILE = "Class.txt"
STUDENT_FILE = "Student.txt"
TEACHER_FILE = "Teacher.txt"

CLASS_PATH = Path(CLASS_FILE)
STUDENT_PATH = Path(STUDENT_FILE)
TEACHER_PATH = Path(TEACHER_FILE)

CLASS_HEADER = "ID | Name"
STUDENT_HEADER = "ID | Name | Birthday | Phone No. | Class_ID"
TEACHER_HEADER = "ID | Name | Birthday | Phone No. | H.O.C"

TABLES = {
    "class": (CLASS_FILE, CLASS_HEADER),
    "student": (STUDENT_FILE, STUDENT_HEADER),
    "teacher": (TEACHER_FILE, TEACHER_HEADER),
    "test": ("test.txt", "ID | Name"),
}

SEPARATOR = " | "


class DBQuery:
    def __init__(self):
        self._reset()

    def _reset(self):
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

        lines = Path(self._entity).read_text(encoding="utf-8").splitlines()
        headers = self._entity_header.lower().split(SEPARATOR)
        match = []  # result

        def condition(d_line):
            if not self._condition:  # if empty
                return True

            return (
                d_line[self._condition] == self._condition_value
            )  # Ex: d_line["id"] == 1

        def return_column(d_line):
            if not self._column_name:
                return d_line  # return every value

            result = {}
            for col in self._column_name:
                result[col] = d_line[col]

            return result

        # goes through each line
        for line in lines[1:]:
            if not line:
                continue

            d_line = dict(zip(headers, line.split(SEPARATOR)))

            if condition(d_line):  # Condition met
                match.append(return_column(d_line))

        self._reset()
        return match

    def where(self, col_name: str, value: int | str):  # Condition to return
        self._condition = col_name
        self._condition_value = value

        return self

    def select(self, col_names):  # Tell what to return
        if isinstance(col_names, str):
            col_names = [col_names]

        self._column_name = col_names

        return self

    def create_index(self, table_name, column_name):
        rows = self.from_(table_name).get()
        pair = [[r[column_name.lower()], r] for r in rows]
        tree = build_tree(pair, 0, len(pair))
        with open(f"{table_name.lower()}.{column_name.lower()}.index", "wb") as f:
            pickle.dump(tree, f)

    def from_(self, table_name: str):  # Which entity
        table = table_name.lower()
        if table not in TABLES:
            raise ValueError(f"Unknown table: {table_name}")

        self._entity, self._entity_header = TABLES[table]

        return self

    def insert(self, table_name: str, data):
        self.from_(table_name)
        data = asdict(data)

        with open(self._entity, "a", encoding="utf-8") as f:
            f.write(SEPARATOR.join(str(v) for v in data.values()) + "\n")

        self._reset()
        return self

    def update(self, table_name: str, data):
        self.from_(table_name)
        data = asdict(data)
        headers = self._entity_header.lower().split(SEPARATOR)

        lines = Path(self._entity).read_text(encoding="utf-8").splitlines()
        for i in range(1, len(lines)):
            if not lines[i]:
                continue

            d_line = dict(zip(headers, lines[i].split(SEPARATOR)))
            if d_line[self._condition] == str(self._condition_value):
                lines[i] = SEPARATOR.join(str(v) for v in data.values())

        Path(self._entity).write_text("\n".join(lines) + "\n", encoding="utf-8")

        self._reset()
        return self

    def delete(self, table_name: str):
        if not self._condition:
            print("delete() needs a where() condition")
            return

        self.from_(table_name)
        headers = self._entity_header.lower().split(SEPARATOR)

        lines = Path(self._entity).read_text(encoding="utf-8").splitlines()
        new_file = [lines[0]]
        for line in lines[1:]:
            if not line:
                continue

            d_line = dict(zip(headers, line.split(SEPARATOR)))
            if d_line[self._condition] != str(self._condition_value):
                new_file.append(line)

        Path(self._entity).write_text("\n".join(new_file) + "\n", encoding="utf-8")

        self._reset()
        return self


# dbQuery.select([‘id',’name']).where(‘class_id', 1).from(‘student').get()
