import mysql.connector as mysql
import pyttsx3 as pt

conn = mysql.connect(
    host="localhost",
    user="root",
    password="password",
    database="Contact_App"
)
cursor = conn.cursor()

# q1 = cursor.execute("""
# CREATE TABLE IF NOT EXISTS students (
#     id INT AUTO_INCREMENT PRIMARY KEY,
#     name VARCHAR(100),
#     age INT,
#     branch VARCHAR(100),
#     email VARCHAR(50) UNIQUE
# )
# """)
# conn.commit()

def add(name,age,branch,email):
    try :
     q2 = '''Insert into students (name,age,branch,email) values
            (%s,%s,%s,%s) '''
     d2 = (name,age,branch,email)
     cursor.execute(q2,d2)
     conn.commit()
     print("Contact added successfully!")
     pt.speak("Contact added successfully!")
    except :
        print("Duplicate email !\nPlease insert a valid email")
        pt.speak("Duplicate email !\nPlease insert a valid email")


def view():
    q3 = "select * from students"
    cursor.execute(q3)
    result = cursor.fetchall()
    print(" \n ---  Details  ---")
    for v in result:
        print(f"ID: {v[0]}, Name: {v[1]}, age: {v[2]}, Branch : {v[3]}, Email: {v[4]}")

    print("Details viewed successfully !")
    pt.speak("Details viewed successfully !")


def see(id):
    q6 = "select * from students where id = %s"
    cursor.execute(q6,(id,))
    print(f"Detail of {id} :\n")
    result = cursor.fetchall()
    if result :
     for v in result:
        print(f"ID: {v[0]}, Name: {v[1]}, age: {v[2]}, Branch : {v[3]}, Email: {v[4]}")
        pt.speak("Details viewed successfully !")
        print("Details viewed successfully !")
    else :
        print("No details found !")

def update(id,name,age,branch,email):
    q4 ='''Update students
           SET name = %s, age = %s,branch = %s ,email = %s
           where id = %s
        '''
    d3 = (name,age,branch,email,id)
    cursor.execute(q4,d3)

    conn.commit()
    print("Contact updated successfully!")
    pt.speak("Contact updated successfully!")


def delete(id):
    q5 = '''DELETE FROM students 
            WHERE id =%s
         '''
    cursor.execute(q5,(id))
    conn.commit()
    print("Contact deleted successfully!")
    pt.speak("Contact deleted successfully!")

while True:
    print("\n  -----Menu-----")
    print('''
  1. Add Contact
  2. View Contacts
  3. Update Contact
  4. Delete Contact
  5. Exit
  6. Search contact
''')

    n = int(input("Enter the choice : "))

    if(n==1):
        name = input("Enter students's Name : ")
        age = int(input("Enter student's age : "))
        branch = input("Enter student's branch : ")
        email = input("Enter student's email : ")
        add(name,age,branch,email)

    elif(n==2):
        # print("-- Details --\n")
        view()

    elif(n==3):
        i_d = int(input("Enter students id : "))
        nm = input("Enter New Name : ")
        a = int(input("Enter New age : "))
        b = input("Enter New branch : ")
        mail = input("Enter New email : ")
        update(i_d,nm,a,b,mail)

    elif(n==4):
        id = int(input("Enter Student's ID : "))
        delete(id)

    elif(n==5):
        print("Exited successfully !")
        pt.speak("Exited successfully !")
        break

    elif(n==6):
        # print("-- Details --\n")
        id = []
        id = int(input("Enter Id to search : "))
        see(id)

    else :
        print("Enter a valid option !")
        pt.speak("Enter a valid option !")

cursor.close()
conn.close()


    


