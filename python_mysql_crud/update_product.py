import mysql.connector

connexion = mysql.connector.connect(host="localhost", user="root", password="root", database="magasin")
curseur = connexion.cursor()

sql = "UPDATE produits SET prix = %s, stock = %s WHERE id = %s"
valeurs = (39.99, 15, 1)

curseur.execute(sql, valeurs)
connexion.commit()

print("Produit modifié avec succès")

curseur.close()
connexion.close()