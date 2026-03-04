import os
from db.connect import DBManager

MIGRATIONS_PATH = "migrations"


def run_migration():
    for filename in os.listdir(MIGRATIONS_PATH):
        if not filename.endswith(".py"):
            with open(os.path.join(MIGRATIONS_PATH, filename), "r") as f:
                sql = f.read()

            with DBManager() as cursor:
                cursor.execute(sql)
            print('applied {}'.format(filename))


# print(os.listdir(MIGRATIONS_PATH))
if __name__ == '__main__':
    run_migration()
