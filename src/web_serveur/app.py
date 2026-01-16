from flask import Flask, render_template, request, redirect, url_for, session
from flask import jsonify

#from server_web.script import move_robot, position_robot

from view import view

PASSWORD = "2593"

def create_server(webthread,view):


    app = Flask(__name__)
    app.secret_key = 'le_mot_de_passe_secret_a_changer'

     

    # login
    @app.route('/login', methods=['GET', 'POST'])
    def login():
        if request.method == 'POST':
            if request.form['password'] == PASSWORD:
                session['authentifie'] = True
                return redirect(url_for('index'))
            return render_template('login.html', erreur="Mot de passe incorrect")
        return render_template('login.html')

    @app.route('/')
    def index():
        if not session.get('authentifie'):
            return redirect(url_for('login'))
        return render_template('interfacev0.html')

    @app.route('/logout')
    def logout():
        session['authentifie'] = False
        return redirect(url_for('login'))


    @app.route('/move', methods=['POST'])
    def move():
        if not session.get('authentifie'):
            return redirect(url_for('login'))

        # Récupération JSON envoyé par ton JS
        data = request.get_json()
        print("server", data)

        if webthread is not None:
            webthread.do(webthread.user.move,data) 

        return 'Commande envoyée'


    @app.route('/etat', methods=['POST'])
    def etat():
        if not session.get('authentifie'):
            return redirect(url_for('login'))
        etat = request.form['etat']
        print("Etat",etat)

        if webthread is not None:
            webthread.do(webthread.user.switch)

        return 'Commande envoyée : ' + etat


    # retour des données  

    @app.route('/position')
    def position():
        return jsonify(view)
    
    
    @app.route('/adresse', methods=['POST'])
    def adresse():
        if not session.get('authentifie'):
            return jsonify({"error": "Non autorisé"}), 403

        data = request.get_json()
        adresse = data.get("adresse")

        print("Adresse reçue :", adresse)
        return jsonify({"status": "ok", "adresse": adresse})
    
    return app



if __name__ == "__main__":


    app = create_server(None,view)
    app.run(host='0.0.0.0', port=5000)
