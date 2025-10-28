import os
import shutil

print("🔄 Creating fresh authentication setup...")

# Kill any running Python processes
os.system('taskkill /f /im python.exe 2>nul')

# Delete database
if os.path.exists('instance/lostfound.db'):
    os.remove('instance/lostfound.db')
    print("✅ Database deleted")

print("✅ Ready! Now run: python run.py")