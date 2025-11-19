
from flask import Flask, render_template, request, redirect, url_for, session
from flask import jsonify


PASSWORD = "2593"

def create_server(webthread):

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
        return render_template('index.html')

    @app.route('/logout')
    def logout():
        session['authentifie'] = False
        return redirect(url_for('login'))


    # action du robot
    @app.route('/move', methods=['POST'])
    def move():
        if not session.get('authentifie'):
            return redirect(url_for('login'))
        direction = request.form['direction']


        is_active = True
        if direction == "avant":
            is_active = True
        else:
            is_active = False


        # Ici on contrôle le robot

        print("SERVEUR WEB : direction choisi ",is_active)

        webthread.do(webthread.user.move,is_active) 
        
        return 'Commande envoyée : ' + direction

    @app.route('/switch', methods=['POST'])
    def switch():
        if not session.get('authentifie'):
            return redirect(url_for('login'))
        
        webthread.do(webthread.user.switch)
        return 'Changement d\'utilisateur'


    # retour de position 
    @app.route('/position')
    def position():
        return jsonify({"user":webthread.global_infos.get_is_web_controled()})

    return app
