from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return "Hello World! My API is running."

@app.route('/data')
def get_data():
    return jsonify({
        "status": "success",
        "message": "Data retrieved from container",
        "items": [1, 2, 3, 4, 5]
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

