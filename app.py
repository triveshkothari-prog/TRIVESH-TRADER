from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "Hello, this is TRIVESH TRADER API."

if __name__ == '__main__':
    app.run(debug=True)