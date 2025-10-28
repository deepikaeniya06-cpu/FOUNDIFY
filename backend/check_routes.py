# check_routes.py
from app import create_app

app = create_app()

print("🔍 CHECKING ALL AVAILABLE ENDPOINTS:")
print("=" * 50)

with app.app_context():
    for rule in app.url_map.iter_rules():
        if rule.endpoint != 'static':  # Skip static files
            methods = ', '.join(rule.methods)
            print(f"🌐 {methods:15} {rule.rule}")

print("=" * 50)