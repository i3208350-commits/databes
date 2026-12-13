import mysql.connector
from fastapi import HTTPException
def get_connection():
    return mysql.connector.connect(
        host="localhost",port=3306, user="root", password="kodkod", database="school")

def creata_table():
    connection = get_connection()
    try:
        cursor = connection.cursor()
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS tickets (
                id INT AUTO_INCREMENT PRIMARY KEY,
                customer_name VARCHAR(100) NOT NULL,
                title VARCHAR(150) NOT NULL,
                description TEXT,
                priority VARCHAR(10),
                status  VARCHAR(20)
            )
            """
        )
    finally:
        connection.close()
        
def get_all_students():
    connection = get_connection()
    try:
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT id, customer_name, title,description,priority,status FROM tickets ")
        return cursor.fetchall()
    finally:
        connection.close()
        
def create_student(ticket):
    connection = get_connection()
    try:
        cursor = connection.cursor()
        cursor.execute(
            "INSERT INTO tickets(customer_name,title,description,priority,status) VALUES (%s, %s, %s, %s, %s)",
            (ticket.customer_name, ticket.title,ticket.description,ticket.priority,ticket.status))
        connection.commit()
        new_id = cursor.lastrowid
    except mysql.connector.IntegrityError:
        raise ValueError("a student with email  already exists")
    finally:
        connection.close()
    return new_id
def select_id(id):
   
    connection = get_connection()
    try:
        cursor = connection.cursor(dictionary=True)
        cursor.execute(
            "SELECT * FROM tickets WHERE id = %s", (id,))
        return cursor.fetchone()
    finally:
        connection.close()
        
def delete_student(id):
    connection = get_connection()
    try:
        cursor = connection.cursor()
        cursor.execute("DELETE FROM tickets WHERE id = %s", (id,))
        connection.commit()
        return cursor.rowcount > 0
    finally:
        connection.close()
        
def update(id,status):
    connection=get_connection()
    try:
        x=select_id(id)
        print(x["status"])
        if x["status"]=="OPEN" and status!="IN_PROGRESS" and status!="CLOSED":
            raise HTTPException(status_code=409)
        if x["status"]=="IN_PROGRESS" and status != "CLOSED":
            raise HTTPException(status_code=409)
        if x["status"]=="CLOSED":
            raise HTTPException(status_code=409)
        cursor=connection.cursor()
        cursor.execute("UPDATE tickets SET status=%s WHERE id=%s",
        (status,id))
        connection.commit()
        return status
    finally:
        connection.close()               
def get_all(priority,status):
    connection = get_connection()
    try:
        if not priority and not status:              
            cursor = connection.cursor(dictionary=True)
            cursor.execute("SELECT * FROM tickets")
            return cursor.fetchall()
        elif not priority:
            cursor = connection.cursor(dictionary=True)
            cursor.execute("SELECT * FROM tickets WHERE status=%s",(status,))
            return cursor.fetchall()
        elif not status:
            cursor = connection.cursor(dictionary=True)
            cursor.execute("SELECT * FROM tickets WHERE priority=%s",(priority,))
            return cursor.fetchall()
        else:
            cursor = connection.cursor(dictionary=True)
            cursor.execute("SELECT * FROM tickets WHERE priority=%s and status=%s",(priority,status))
            return cursor.fetchall()
             
    finally:
        connection.close()
        
# def summary():



def total():
    connection = get_connection()
    try:
        cursor = connection.cursor()
        cursor.execute("select count(id) from tickets")
        x=cursor.fetchone()
        
        
        
        return x[0]
    finally:
        connection.close()
def open_all():
    connection = get_connection()
    try:
        open_all=0
        cursor = connection.cursor()
        cursor.execute("SELECT * from tickets")
        x=cursor.fetchall()
        for i in x:
            
            if i[5]=="OPEN":
                open_all+=1
        return open_all
    finally:
        connection.close()
    
def in_progress():
    connection = get_connection()
    try:
        in_progress=0
        cursor = connection.cursor()
        cursor.execute("SELECT * from tickets")
        x=cursor.fetchall()
        for i in x:
            if i[5]=="IN_PROGRESS":
                in_progress+=1
        return in_progress
    finally:
        connection.close()
        
def closed():
    connection = get_connection()
    try:
        closed=0
        cursor = connection.cursor()
        cursor.execute("SELECT * from tickets")
        x=cursor.fetchall()
        for i in x:
            if i[5]=="CLOSED":
                closed+=1
        return closed
    finally:
        connection.close()
