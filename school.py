# pylint:disable=C0111,C0103

import sqlite3

def students_from_city(db, city):
    """return a list of students from a specific city"""
    query = "SELECT * FROM students WHERE birth_city = ?"
    db.execute(query, (city,))
    results = db.fetchall()
    return results

# To test your code, you can **run it** before running `make`
# Uncomment the following lines to test manually:
# if __name__ == "__main__":
#     conn = sqlite3.connect('data/school.sqlite')
#     db = conn.cursor()
#     print(students_from_city(db, 'Paris'))
#     print(students_from_city(db, 'London'))
#     conn.close()
