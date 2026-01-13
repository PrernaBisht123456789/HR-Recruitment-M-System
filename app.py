import sqlite3

def connect():
    return sqlite3.connect("hr.db")

def apply_job():
    name = input("Enter Name: ")
    email = input("Enter Email: ")
    phone = input("Enter Phone: ")
    skill = input("Enter Skill (Python/SQL/Java etc): ")
    exp = int(input("Enter Experience (Years): "))

    con = connect()
    cur = con.cursor()
    cur.execute("INSERT INTO candidates (name,email,phone,skill,experience,status) VALUES (?,?,?,?,?,?)",
                (name,email,phone,skill,exp,"Applied"))
    con.commit()
    con.close()
    print("Application Submitted Successfully")

def view_candidates():
    con = connect()
    cur = con.cursor()
    cur.execute("SELECT * FROM candidates")
    data = cur.fetchall()
    con.close()

    print("\nID | Name | Skill | Experience | Status")
    for i in data:
        print(i)

def search_by_skill():
    skill = input("Enter Skill to Search: ")
    con = connect()
    cur = con.cursor()
    cur.execute("SELECT * FROM candidates WHERE skill=?", (skill,))
    data = cur.fetchall()
    con.close()

    for i in data:
        print(i)

def shortlist():
    cid = int(input("Enter Candidate ID to Shortlist: "))
    con = connect()
    cur = con.cursor()
    cur.execute("UPDATE candidates SET status='Shortlisted' WHERE id=?", (cid,))
    con.commit()
    con.close()
    print("Candidate Shortlisted")

def reject():
    cid = int(input("Enter Candidate ID to Reject: "))
    con = connect()
    cur = con.cursor()
    cur.execute("UPDATE candidates SET status='Rejected' WHERE id=?", (cid,))
    con.commit()
    con.close()
    print("Candidate Rejected")

while True:
    print("\n----- HR Recruitment System -----")
    print("1. Apply for Job")
    print("2. View All Candidates")
    print("3. Search Candidate by Skill")
    print("4. Shortlist Candidate")
    print("5. Reject Candidate")
    print("6. Exit")

    ch = input("Enter Choice: ")

    if ch=="1":
        apply_job()
    elif ch=="2":
        view_candidates()
    elif ch=="3":
        search_by_skill()
    elif ch=="4":
        shortlist()
    elif ch=="5":
        reject()
    elif ch=="6":
        break
    else:
        print("Invalid Choice")