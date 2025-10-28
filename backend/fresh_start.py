import os
import subprocess
import time

print("🔄 Starting fresh setup...")

# Kill Python processes
print("🔫 Killing Python processes...")
os.system('taskkill /f /im python.exe 2>nul')

# Wait a moment
time.sleep(2)

# Delete database
print("🗑️ Deleting old database...")
try:
    if os.path.exists('instance/lostfound.db'):
        os.remove('instance/lostfound.db')
        print("✅ Database deleted")
    else:
        print("✅ No database found")
except Exception as e:
    print(f"⚠️ Could not delete database: {e}")

# Start server
print("🚀 Starting server...")
os.system('python run.py')