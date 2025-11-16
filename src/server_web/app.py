from flask import Flask, render_template, request, redirect, url_for, session

from server_web.script import move_robot, position_robot


class WebUser():
    def __init__(self,view,notify):
        self.view = view
        self.notify = notify


    def print(self,val):
        self.notify("web","PRINT",{"value":val})


web_user = None
def set_web_user(web_user):
    print("set web user", web_user)
    web_user = web_user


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
    # Ici on contrôle le robot
    print(web_user)
    web_user.print("Coucou de la part du web user")
    
    #move_robot(direction)   # appel fonction externe
    return 'Commande envoyée : ' + direction

@app.route('/shutdown', methods=['POST'])
def shutdown():
    func = request.environ.get('werkzeug.server.shutdown')
    if func is None:
        raise RuntimeError('Not running with the Werkzeug Server')
    func()
    web_user.shutdown()


    return 'Server shutting down...'


# retour de position 
from flask import jsonify

@app.route('/position')
def position():
    return jsonify(position_robot)


if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)
