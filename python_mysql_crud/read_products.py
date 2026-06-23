import mysql.connector

connexion = mysql.connector.connect(host="localhost", user="root", password="", database="magasin")
curseur = connexion.cursor()

sql = "SELECT id, nom, prix, stock FROM produits"
curseur.execute(sql)

produits = curseur.fetchall()

for produit in produits:
    print(produit)

curseur.close()
connexion.close()