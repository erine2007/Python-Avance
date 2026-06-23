import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="magasin"
    )

def create_product(nom, prix, stock):
    connexion = get_connection()
    curseur = connexion.cursor()
    sql = "INSERT INTO produits (nom, prix, stock) VALUES (%s, %s, %s)"
    curseur.execute(sql, (nom, prix, stock))
    connexion.commit()
    curseur.close()
    connexion.close()

def read_products():
    connexion = get_connection()
    curseur = connexion.cursor()
    curseur.execute("SELECT id, nom, prix, stock FROM produits")
    produits = curseur.fetchall()
    curseur.close()
    connexion.close()
    return produits

def update_product(product_id, prix, stock):
    connexion = get_connection()
    curseur = connexion.cursor()
    sql = "UPDATE produits SET prix = %s, stock = %s WHERE id = %s"
    curseur.execute(sql, (prix, stock, product_id))
    connexion.commit()
    curseur.close()
    connexion.close()

def delete_product(product_id):
    connexion = get_connection()
    curseur = connexion.cursor()
    sql = "DELETE FROM produits WHERE id = %s"
    curseur.execute(sql, (product_id,))
    connexion.commit()
    curseur.close()
    connexion.close()

create_product("Souris", 19.99, 25)
for produit in read_products():
    print(produit)
update_product(1, 15.99, 30)
delete_product(1)