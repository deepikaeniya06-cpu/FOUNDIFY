from flask import Flask

app = Flask(__name__)

@app.route('/')
def hello():
    return "Hello World - Direct Flask!"

@app.route('/test')
def test():
    return "Test route working!"

@app.route('/api')
def api():
    return "API route working!"

if __name__ == '__main__':
    print("Starting simple Flask server...")
    print("Test these URLs:")
    print("http://localhost:5000/")
    print("http://localhost:5000/test") 
    print("http://localhost:5000/api")
    app.run(debug=True, port=5000)