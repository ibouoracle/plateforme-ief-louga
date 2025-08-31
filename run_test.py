#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Test d'importation avec sortie directe
"""

import subprocess
import sys
import os

def run_test():
    try:
        # Changer vers le répertoire de travail
        os.chdir(r"D:\Formations\S3\Projet tutoriel\Projets")
        
        # Lancer le test
        result = subprocess.run([sys.executable, "quick_test.py"], 
                              capture_output=True, text=True, encoding='utf-8')
        
        print("STDOUT:")
        print(result.stdout)
        
        if result.stderr:
            print("STDERR:")
            print(result.stderr)
            
        print(f"Return code: {result.returncode}")
        
    except Exception as e:
        print(f"Erreur: {e}")

if __name__ == "__main__":
    run_test()
