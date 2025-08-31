import sys
import os

print("Test basic imports")

try:
    sys.path.append(os.path.join(os.path.dirname(__file__), 'plateforme_ief_louga'))
    print("Path added")
    
    print("Attempting app import...")
    import app
    print("App module imported")
    
    print("Attempting create_app import...")
    from app import create_app
    print("create_app imported")
    
except Exception as e:
    print(f"Import error: {e}")
    import traceback
    traceback.print_exc()

print("Test completed")
