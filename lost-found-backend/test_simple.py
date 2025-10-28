from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def hello():
    return jsonify({"message": "Simple Flask works!"})

@app.route('/api/test')
def test():
    return jsonify({"message": "Test endpoint works!"})

if __name__ == '__main__':
    print("Starting simple Flask test...")
    app.run(debug=True, port=5000)
    