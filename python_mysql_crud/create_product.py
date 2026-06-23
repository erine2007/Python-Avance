import mysql.connector

connexion = mysql.connector.connect(host="localhost", user="root", password="", database="magasin")
curseur = connexion.cursor()

sql = "INSERT INTO produits (nom, prix, stock) VALUES (%s, %s, %s)"
valeurs = ("Clavier", 49.99, 10)

curseur.execute(sql, valeurs)
connexion.commit()

print("Produit ajouté avec succès")

curseur.close()
connexion.close()