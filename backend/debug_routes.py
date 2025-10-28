# debug_routes.py
import sys
import os

print("🔧 Debugging route registration...")

try:
    # Add current directory to path
    sys.path.append(os.path.dirname(__file__))
    
    from app import create_app
    
    app = create_app()
    
    print("✅ App created successfully")
    print("📋 Registered routes:")
    
    routes = list(app.url_map.iter_rules())
    if routes:
        for rule in routes:
            print(f"  {rule}")
        print(f"🎯 Total routes: {len(routes)}")
    else:
        print("❌ No routes registered!")
        
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()