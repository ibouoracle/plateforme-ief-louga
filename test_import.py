#!/usr/bin/env python3
"""
Script de test pour l'importation des données Excel
"""

import requests
import json

# URL de base de l'application
BASE_URL = "http://127.0.0.1:5000"

def test_analyze_excel():
    """Tester l'analyse des fichiers Excel"""
    print("🔍 Test de l'analyse des fichiers Excel...")
    
    # Se connecter d'abord
    session = requests.Session()
    
    # Page de connexion
    response = session.get(f"{BASE_URL}/auth/login")
    print(f"Status connexion page: {response.status_code}")
    
    # Connexion
    login_data = {
        'username': 'admin',
        'password': 'admin123'
    }
    response = session.post(f"{BASE_URL}/auth/login", data=login_data)
    print(f"Status connexion POST: {response.status_code}")
    
    # Test de l'analyse
    response = session.get(f"{BASE_URL}/admin/analyze-excel")
    print(f"Status analyse: {response.status_code}")
    
    if response.status_code == 200:
        data = response.json()
        print("✅ Analyse réussie !")
        print(json.dumps(data, indent=2, ensure_ascii=False))
    else:
        print(f"❌ Erreur lors de l'analyse: {response.text}")

def test_import_data():
    """Tester l'importation des données"""
    print("\n📥 Test de l'importation des données...")
    
    # Se connecter d'abord
    session = requests.Session()
    
    # Page de connexion
    response = session.get(f"{BASE_URL}/auth/login")
    print(f"Status connexion page: {response.status_code}")
    
    # Connexion
    login_data = {
        'username': 'admin',
        'password': 'admin123'
    }
    response = session.post(f"{BASE_URL}/auth/login", data=login_data)
    print(f"Status connexion POST: {response.status_code}")
    
    # Test de l'importation
    response = session.post(f"{BASE_URL}/admin/import-data")
    print(f"Status importation: {response.status_code}")
    
    if response.status_code == 200:
        data = response.json()
        print("✅ Importation réussie !")
        print(json.dumps(data, indent=2, ensure_ascii=False))
    else:
        print(f"❌ Erreur lors de l'importation: {response.text}")

if __name__ == "__main__":
    print("🚀 Tests d'importation des données Excel")
    print("=" * 50)
    
    try:
        test_analyze_excel()
        test_import_data()
        print("\n✅ Tests terminés !")
    except Exception as e:
        print(f"❌ Erreur lors des tests: {e}")
