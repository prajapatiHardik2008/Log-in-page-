from flask import Flask, request, jsonify, render_template
from user import users
app = Flask(__name__)

@app.route('/')
def hellow():
    return render_template('index.html')

@app.route('/log', methods=['POST'])
def log():
    data = request.get_json()
    username = data.get('username')
    password   = data.get('password')

    if not username :
        return jsonify({"ans": "User name  not received."})
    elif not password :
        return jsonify({"ans":"password not received "})
    else:
        if username in  users and password == users[username]:
            return jsonify({"ans":"oky"})
        else:
            return jsonify({"ans":"not"})

if __name__ == '__main__':
    app.run(debug=True)

 