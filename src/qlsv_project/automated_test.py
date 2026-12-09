import time

from dbquery import SEPARATOR, DBQuery

dbQuery = DBQuery()


def add_1m_students():
    with open("test.txt", "w") as f:
        f.writelines(SEPARATOR.join([str(i), "STUDENT"]) + "\n" for i in range(1000000))


def get_search_time(id):
    start = time.perf_counter()
    find = dbQuery.from_("test").where("id", id).get()
    elapsed = time.perf_counter() - start
    print(find)
    print(f"Time: {elapsed:.3f}")
