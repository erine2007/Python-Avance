import mysql.connector

connexion = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",      
    database="crud_test" 
)

if connexion.is_connected():
    print("Connexion réussie à MySQL !")

connexion.close()