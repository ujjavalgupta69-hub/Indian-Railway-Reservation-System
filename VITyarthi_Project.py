import sqlite3
from datetime import datetime
import random

# Database connection
con = sqlite3.connect("railway.db")
cur = con.cursor()

# create tables if not exist
cur.execute("""
CREATE TABLE IF NOT EXISTS trains(
    train_no INTEGER PRIMARY KEY,
    name TEXT,
    source TEXT,
    dest TEXT,
    seats INTEGER,
    fare INTEGER
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS bookings(
    pnr TEXT PRIMARY KEY,
    train_no INTEGER,
    pname TEXT,
    age INTEGER,
    gender TEXT,
    seats_booked INTEGER,
    doj TEXT,
    FOREIGN KEY(train_no) REFERENCES trains(train_no)
)
""")

con.commit()

# -------------------------------
# PRE-LOADED TRAINS INSERT BLOCK
# -------------------------------

cur.execute("SELECT COUNT(*) FROM trains")
count = cur.fetchone()[0]

if count == 0:
    pre_trains = [
        (12150, "Bhopal-Patna Express", "Bhopal", "Patna", 550, 690),
        (12001, "Bhopal-Delhi Shatabdi", "Bhopal", "Delhi", 300, 750),
        (19002, "Avantika Express", "Indore", "Mumbai", 450, 620),
        (22646, "Ahilya Express", "Bhopal", "Chennai", 500, 830),
        (18237, "Chhattisgarh Express", "Raipur", "Delhi", 600, 560)
    ]

    cur.executemany("INSERT INTO trains VALUES (?,?,?,?,?,?)", pre_trains)
    con.commit()
    print("Pre-loaded trains added successfully!\n")


# -------------------------------
# MAIN FUNCTIONS
# -------------------------------

def add_train():
    print("\n--- Add Train ---")
    try:
        tno = int(input("Train Number: "))
        name = input("Train Name: ")
        src = input("Source: ")
        dst = input("Destination: ")
        seats = int(input("Total Seats: "))
        fare = int(input("Ticket Fare: "))

        cur.execute("INSERT INTO trains VALUES(?,?,?,?,?,?)",
                    (tno, name, src, dst, seats, fare))
        con.commit()
        print("Train added successfully!\n")

    except Exception as e:
        print("Error adding train:", e)


def view_trains():
    print("\n--- Train List ---")
    cur.execute("SELECT * FROM trains")
    data = cur.fetchall()

    if not data:
        print("No trains found.\n")
        return

    for t in data:
        print(f"Train No: {t[0]}, Name: {t[1]}, From {t[2]} To {t[3]}, Seats={t[4]}, Fare={t[5]}")
    print()


def generate_pnr():
    return "PNR" + str(random.randint(100000, 999999))


def check_availability(train_no):
    cur.execute("SELECT seats FROM trains WHERE train_no=?", (train_no,))
    t = cur.fetchone()
    if not t:
        return None

    total = t[0]

    cur.execute("SELECT SUM(seats_booked) FROM bookings WHERE train_no=?", (train_no,))
    booked = cur.fetchone()[0]
    if booked is None:
        booked = 0

    return total - booked


def book_ticket():
    print("\n--- Book Ticket ---")
    try:
        train_no = int(input("Train Number: "))

        cur.execute("SELECT * FROM trains WHERE train_no=?", (train_no,))
        t = cur.fetchone()

        if not t:
            print("Train not found.\n")
            return

        available = check_availability(train_no)
        print("Seats Available:", available)

        seats_req = int(input("Seats to book: "))
        if seats_req > available:
            print("Not enough seats.\n")
            return

        pname = input("Passenger Name: ")
        age = int(input("Age: "))
        gender = input("Gender (M/F): ")
        doj = input("Date of Journey (DD-MM-YYYY): ")

        try:
            datetime.strptime(doj, "%d-%m-%Y")
        except:
            print("Invalid date format.\n")
            return

        pnr = generate_pnr()

        cur.execute("INSERT INTO bookings VALUES(?,?,?,?,?,?,?)",
                    (pnr, train_no, pname, age, gender, seats_req, doj))
        con.commit()

        print(f"Ticket Booked! Your PNR = {pnr}\n")

    except Exception as e:
        print("Error:", e)


def cancel_ticket():
    print("\n--- Cancel Ticket ---")
    pnr = input("Enter PNR: ")

    cur.execute("SELECT * FROM bookings WHERE pnr=?", (pnr,))
    data = cur.fetchone()

    if not data:
        print("No ticket found for this PNR.\n")
        return

    cur.execute("DELETE FROM bookings WHERE pnr=?", (pnr,))
    con.commit()

    print("Ticket cancelled successfully.\n")


def passenger_list():
    print("\n--- Passenger List ---")
    train_no = int(input("Train Number: "))

    cur.execute("SELECT * FROM bookings WHERE train_no=?", (train_no,))
    data = cur.fetchall()

    if not data:
        print("No passengers for this train.\n")
        return

    for p in data:
        print(f"PNR: {p[0]}, Name: {p[2]}, Age: {p[3]}, Gender: {p[4]}, Seats: {p[5]}, DOJ: {p[6]}")
    print()


def main_menu():
    while True:
        print("===== Railway Ticket Reservation System =====")
        print("1. Add Train")
        print("2. View Train List")
        print("3. Book Ticket")
        print("4. Cancel Ticket")
        print("5. Passenger List")
        print("6. Exit")

        ch = input("Enter choice: ")

        if ch == "1":
            add_train()
        elif ch == "2":
            view_trains()
        elif ch == "3":
            book_ticket()
        elif ch == "4":
            cancel_ticket()
        elif ch == "5":
            passenger_list()
        elif ch == "6":
            print("Exiting...")
            break
        else:
            print("Invalid choice!\n")


if __name__ == "__main__":
    main_menu()
