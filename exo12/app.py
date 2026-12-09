from flask import Flask, render_template, request, redirect
import pymysql
import json
app = Flask(__name__)

# On utilise une fonction pour se connecter à chaque fois
def get_db_connection():
    return pymysql.connect(
        host='127.0.0.1',
        port=3306,
        user='pravan',            
        password='pravan2021',     
        database='db_persons'
    )

# Route pour afficher le formulaire
@app.route('/formAdd')
def form_add():
    return render_template('formAdd.html')

# Route pour traiter l'ajout (Slide 33)
@app.route('/addPerson', methods=['POST'])
def add_person():
    nom = request.form['valNom']
    prenom = request.form['valPrenom']
    points = request.form['valPoints']

    conn = get_db_connection()
    cursor = conn.cursor()

    sql = "INSERT INTO Person (nom, prenom, points) VALUES (%s, %s, %s)"
    cursor.execute(sql, (nom, prenom, points))
    
    conn.commit()

    cursor.close()
    conn.close()

    return "Personne ajoutée avec succès ! <a href='/formAdd'>Ajouter une autre</a>"
#EXO 13

# Route pour afficher le formulaire de mise à jour
@app.route('/formUpdate')
def form_update():
    return render_template('formUpdate.html')

# Route pour traiter la mise à jour (Slide 37)
@app.route('/updatePerson', methods=['POST'])
def update_person():
    val_id = request.form['valId']
    nom = request.form['valNom']
    prenom = request.form['valPrenom']
    points = request.form['valPoints']

    conn = get_db_connection()
    cursor = conn.cursor()

    sql = "UPDATE Person SET nom = %s, prenom = %s, points = %s WHERE id = %s"
    cursor.execute(sql, (nom, prenom, points, val_id))
    
    conn.commit()

    cursor.close()
    conn.close()

    return "Personne mise à jour avec succès ! <a href='/formUpdate'>Mettre à jour une autre</a>"


#EXO 14
# Route pour afficher le formulaire de suppression
@app.route('/formDelete')
def form_delete():
    return render_template('formDelete.html')

# Route pour traiter la suppression (Slide 41)
@app.route('/deletePerson', methods=['POST'])
def delete_person():
    val_id = request.form['valId']

    conn = get_db_connection()
    cursor = conn.cursor()

    sql = "DELETE FROM Person WHERE id = %s"
    cursor.execute(sql, (val_id,))
    
    conn.commit()

    cursor.close()
    conn.close()

    return "Personne supprimée avec succès ! <a href='/formDelete'>Supprimer une autre</a>"

#EXO 15
# Route principale : affiche la liste des personnes (Slide 44)
@app.route('/')
def index():
    conn = get_db_connection()
    cursor = conn.cursor()

    sql = "SELECT id, nom, prenom, points FROM Person"
    cursor.execute(sql)
    
    rows = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template('index.html', persons=rows)



#EXO 116
@app.route('/dataJson')
def data_json():
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute("SELECT id, nom, prenom, points FROM Person")
    rows = cursor.fetchall()
    
    cursor.close()
    conn.close()

    persons_list = []
    for row in rows:
        persons_list.append({
            "id": row[0],
            "nom": row[1],
            "prenom": row[2],
            "points": row[3]
        })

    return json.dumps(persons_list, indent=4)
if __name__ == '__main__':
    app.run(debug=True)