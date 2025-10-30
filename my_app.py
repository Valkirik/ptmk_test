import sys
from database import Database

def mode_1_create_table():
    db = Database()
    db.create_table()
    db.close()
    print("Table 'employees' has been created")

def main():
    mode = sys.argv[1]

    if mode == "1":
        mode_1_create_table()
    else:
        print("You have to write one argument")

if __name__ == "__main__":
    main()