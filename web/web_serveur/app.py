from flask import Flask, render_template, request, redirect, url_for, session

#from server_web.script import move_robot, position_robot

from web_serveur.view import view

app = Flask(__name__)
app.secret_key = 'le_mot_de_passe_secret_a_changer'

PASSWORD = "2593" 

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


# action du robot
@app.route('/move', methods=['POST'])
def move():
    if not session.get('authentifie'):
        return redirect(url_for('login'))
    direction = request.form['direction']

    view["direction"] = direction

    print("server",direction)
    # Ici on contrôle le robot
    #move_robot(direction)   # appel fonction externe
    return 'Commande envoyée : ' + direction

@app.route('/etat', methods=['POST'])
def etat():
    if not session.get('authentifie'):
        return redirect(url_for('login'))
    etat = request.form['etat']
    # Ici on contrôle le robot
    #changermode(etat)   # appel fonction externe
    return 'Commande envoyée : ' + etat



# retour de position 
from flask import jsonify

@app.route('/position')
def position():
    return jsonify(view)


if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)
