from flask import Flask, render_template_string

app = Flask(__name__)

@app.route("/", methods=['POST', 'GET'])
def seite_anzeigen():
    return render_template_string("<html><body>test123</body><html>")


if __name__ == '__main__':
    app.run()
