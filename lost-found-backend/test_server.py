from flask import Flask

app = Flask(__name__)

@app.route('/')
def hello():
    return 'HELLO! Flask is working!'

@app.route('/api/test')
def test():
    return {'message': 'Test endpoint works!'}

if __name__ == '__main__':
    print('🚀 STARTING FLASK SERVER...')
    print('Server will be available at: http://localhost:5000')
    print('Press Ctrl+C to stop the server')
    app.run(host='0.0.0.0', port=5000, debug=True)
