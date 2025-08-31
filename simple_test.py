import sys
import os

print("Starting test...")

try:
    # Add path
    sys.path.append(os.path.join(os.path.dirname(__file__), 'plateforme_ief_louga'))
    print("Path added successfully")
    
    # Try import
    from app import create_app
    print("App imported successfully")
    
    # Create app
    app = create_app()
    print("App created successfully")
    
    # Test in context
    with app.app_context():
        from app.models.etablissement import Etablissement
        from app.models.personnel import Personnel
        print("Models imported successfully")
        
        etab_count = Etablissement.query.count()
        personnel_count = Personnel.query.count()
        print(f"Current counts - Etablissements: {etab_count}, Personnel: {personnel_count}")
        
        # Test small import
        from app.routes.admin import import_etablissements_from_excel
        print("Import function loaded successfully")
        
        count = import_etablissements_from_excel("bd.xlsx")
        print(f"Import completed: {count} etablissements imported")
        
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()

print("Test finished")
