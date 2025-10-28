# debug_flask.py
import traceback

try:
    from flask import Flask
    
    print("✅ Flask imported successfully")
    
    app = Flask(__name__)
    print("✅ Flask app created")

    @app.route('/')
    def hello():
        return "HELLO! Flask is working!"

    print("✅ Route defined")
    
    if __name__ == '__main__':
        print("🚀 Starting Flask server...")
        app.run(debug=True, port=5000)
        print("❌ This should not print immediately")
        
except Exception as e:
    print("❌ ERROR:")
    print(f"Error type: {type(e).__name__}")
    print(f"Error message: {e}")
    traceback.print_exc()
    input("Press Enter to exit...")