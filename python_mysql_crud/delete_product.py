import mysql.connector

connexion = mysql.connector.connect(host="localhost", user="root", password="root", database="magasin")
curseur = connexion.cursor()

sql = "DELETE FROM produits WHERE id = %s"
valeurs = (1,)

curseur.execute(sql, valeurs)
connexion.commit()

print("Produit supprimé avec succès")

curseur.close()
connexion.close()