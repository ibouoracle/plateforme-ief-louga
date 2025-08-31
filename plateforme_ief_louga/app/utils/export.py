#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Module d'Export de Rapports - Plateforme IEF Louga
Data Analyst International
Gestion des exports en différents formats : PDF, Word, Excel
"""

import os
import io
from datetime import datetime
from flask import current_app
import pandas as pd

try:
    from docx import Document
    from docx.shared import Inches, Cm
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    DOCX_AVAILABLE = True
except ImportError:
    DOCX_AVAILABLE = False

try:
    from reportlab.lib import colors
    from reportlab.lib.pagesizes import letter, A4
    from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.units import inch
    PDF_AVAILABLE = True
except ImportError:
    PDF_AVAILABLE = False

try:
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
    EXCEL_AVAILABLE = True
except ImportError:
    EXCEL_AVAILABLE = False

class RapportExporter:
    """Classe pour exporter les rapports en différents formats"""
    
    def __init__(self):
        self.temp_dir = os.path.join(current_app.instance_path, 'temp')
        os.makedirs(self.temp_dir, exist_ok=True)
        
    def export_to_word(self, data, titre, format_type="etablissements"):
        """Export en format Word (.docx)"""
        if not DOCX_AVAILABLE:
            raise ImportError("python-docx n'est pas installé")
            
        doc = Document()
        
        # Titre principal
        title = doc.add_heading(f'Rapport IEF Louga - {titre}', 0)
        title.alignment = WD_ALIGN_PARAGRAPH.CENTER
        
        # Informations du rapport
        info_para = doc.add_paragraph()
        info_para.add_run(f'Date de génération: {datetime.now().strftime("%d/%m/%Y à %H:%M")}\n')
        info_para.add_run(f'Inspection de l\'Éducation et de la Formation - Louga\n')
        info_para.add_run('Data Analyst International')
        
        doc.add_page_break()
        
        if format_type == "etablissements":
            self._add_etablissements_to_word(doc, data)
        elif format_type == "personnel":
            self._add_personnel_to_word(doc, data)
            
        # Sauvegarde
        filename = f"rapport_{format_type}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.docx"
        filepath = os.path.join(self.temp_dir, filename)
        doc.save(filepath)
        
        return filepath, filename
    
    def _add_etablissements_to_word(self, doc, etablissements):
        """Ajouter les données d'établissements au document Word"""
        doc.add_heading('Synthèse des Établissements', level=1)
        
        # Statistiques générales
        total = len(etablissements)
        publics = len([e for e in etablissements if e.type_etablissement == 'Public'])
        prives = total - publics
        avec_contact = len([e for e in etablissements if e.telephone or e.email])
        
        stats_table = doc.add_table(rows=5, cols=2)
        stats_table.style = 'Table Grid'
        
        stats_data = [
            ('Total des établissements', str(total)),
            ('Établissements publics', str(publics)),
            ('Établissements privés', str(prives)),
            ('Avec informations de contact', str(avec_contact)),
            ('Taux de contact', f'{(avec_contact/total*100):.1f}%' if total > 0 else '0%')
        ]
        
        for i, (label, value) in enumerate(stats_data):
            stats_table.cell(i, 0).text = label
            stats_table.cell(i, 1).text = value
            
        doc.add_paragraph()
        
        # Tableau détaillé des établissements
        doc.add_heading('Liste Détaillée', level=2)
        
        if etablissements:
            table = doc.add_table(rows=1, cols=6)
            table.style = 'Table Grid'
            
            # En-têtes
            headers = ['Nom', 'Type', 'Commune', 'Téléphone', 'Email', 'Directeur']
            for i, header in enumerate(headers):
                cell = table.cell(0, i)
                cell.text = header
                cell.paragraphs[0].runs[0].font.bold = True
            
            # Données
            for etablissement in etablissements:
                row = table.add_row()
                row.cells[0].text = etablissement.nom or ''
                row.cells[1].text = etablissement.type_etablissement or ''
                row.cells[2].text = etablissement.commune or ''
                row.cells[3].text = etablissement.telephone or ''
                row.cells[4].text = etablissement.email or ''
                row.cells[5].text = etablissement.directeur or ''
    
    def _add_personnel_to_word(self, doc, personnel_list):
        """Ajouter les données de personnel au document Word"""
        doc.add_heading('Analyse du Personnel', level=1)
        
        # Statistiques démographiques
        total = len(personnel_list)
        hommes = len([p for p in personnel_list if p.genre == 'Homme'])
        femmes = len([p for p in personnel_list if p.genre == 'Femme'])
        enseignants = len([p for p in personnel_list if p.fonction == 'Enseignant'])
        
        stats_table = doc.add_table(rows=4, cols=2)
        stats_table.style = 'Table Grid'
        
        stats_data = [
            ('Total du personnel', str(total)),
            ('Hommes', f'{hommes} ({hommes/total*100:.1f}%)' if total > 0 else '0'),
            ('Femmes', f'{femmes} ({femmes/total*100:.1f}%)' if total > 0 else '0'),
            ('Enseignants', f'{enseignants} ({enseignants/total*100:.1f}%)' if total > 0 else '0')
        ]
        
        for i, (label, value) in enumerate(stats_data):
            stats_table.cell(i, 0).text = label
            stats_table.cell(i, 1).text = value
    
    def export_to_pdf(self, data, titre, format_type="etablissements"):
        """Export en format PDF - Version simplifiée"""
        if not PDF_AVAILABLE:
            # Version simplifiée avec pandas si reportlab n'est pas disponible
            return self._export_simple_pdf(data, titre, format_type)
            
        filename = f"rapport_{format_type}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
        filepath = os.path.join(self.temp_dir, filename)
        
        doc = SimpleDocTemplate(filepath, pagesize=A4)
        styles = getSampleStyleSheet()
        story = []
        
        # Titre
        story.append(Paragraph(f'Rapport IEF Louga - {titre}', styles['Title']))
        story.append(Spacer(1, 30))
        
        # Informations
        info_text = f"""
        Date de génération: {datetime.now().strftime('%d/%m/%Y à %H:%M')}<br/>
        Inspection de l'Éducation et de la Formation - Louga<br/>
        Data Analyst International
        """
        story.append(Paragraph(info_text, styles['Normal']))
        story.append(Spacer(1, 30))
        
        if format_type == "etablissements":
            self._add_etablissements_to_pdf(story, data, styles)
        elif format_type == "personnel":
            self._add_personnel_to_pdf(story, data, styles)
            
        doc.build(story)
        return filepath, filename
    
    def _export_simple_pdf(self, data, titre, format_type):
        """Export PDF simplifié en utilisant pandas"""
        # Créer un fichier HTML temporaire puis le convertir
        filename = f"rapport_{format_type}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.html"
        filepath = os.path.join(self.temp_dir, filename)
        
        html_content = f"""
        <html>
        <head>
            <title>Rapport IEF Louga - {titre}</title>
            <style>
                body {{ font-family: Arial, sans-serif; margin: 20px; }}
                h1 {{ color: #2C3E50; text-align: center; }}
                table {{ border-collapse: collapse; width: 100%; margin: 20px 0; }}
                th, td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
                th {{ background-color: #3498DB; color: white; }}
            </style>
        </head>
        <body>
            <h1>Rapport IEF Louga - {titre}</h1>
            <p>Date: {datetime.now().strftime('%d/%m/%Y à %H:%M')}</p>
            <p>Inspection de l'Éducation et de la Formation - Louga</p>
        """
        
        if format_type == "etablissements" and data:
            df = pd.DataFrame([{
                'Nom': e.nom,
                'Type': e.type_etablissement,
                'Commune': e.commune,
                'Directeur': e.directeur,
                'Téléphone': e.telephone
            } for e in data])
            html_content += "<h2>Liste des Établissements</h2>"
            html_content += df.to_html(index=False, classes='table')
            
        html_content += "</body></html>"
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(html_content)
            
        return filepath, filename
    
    def _add_etablissements_to_pdf(self, story, etablissements, styles):
        """Ajouter les données d'établissements au PDF"""
        story.append(Paragraph('Synthèse des Établissements', styles['Heading2']))
        
        # Statistiques simples
        total = len(etablissements)
        publics = len([e for e in etablissements if e.type_etablissement == 'Public'])
        
        stats_text = f"""
        Total des établissements: {total}<br/>
        Établissements publics: {publics}<br/>
        Établissements privés: {total - publics}
        """
        story.append(Paragraph(stats_text, styles['Normal']))
    
    def _add_personnel_to_pdf(self, story, personnel_list, styles):
        """Ajouter les données de personnel au PDF"""
        story.append(Paragraph('Analyse du Personnel', styles['Heading2']))
        
        total = len(personnel_list)
        hommes = len([p for p in personnel_list if p.genre == 'Homme'])
        
        stats_text = f"""
        Total du personnel: {total}<br/>
        Hommes: {hommes}<br/>
        Femmes: {total - hommes}
        """
        story.append(Paragraph(stats_text, styles['Normal']))
    
    def export_to_excel(self, data, titre, format_type="etablissements"):
        """Export en format Excel (.xlsx)"""
        if not EXCEL_AVAILABLE:
            raise ImportError("openpyxl n'est pas installé")
            
        filename = f"rapport_{format_type}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
        filepath = os.path.join(self.temp_dir, filename)
        
        wb = Workbook()
        
        if format_type == "etablissements":
            self._add_etablissements_to_excel(wb, data)
        elif format_type == "personnel":
            self._add_personnel_to_excel(wb, data)
            
        # Supprimer la feuille par défaut si elle existe encore
        if 'Sheet' in wb.sheetnames:
            wb.remove(wb['Sheet'])
            
        wb.save(filepath)
        return filepath, filename
    
    def _add_etablissements_to_excel(self, wb, etablissements):
        """Ajouter les données d'établissements à Excel"""
        # Feuille principale avec données
        ws_data = wb.create_sheet('Établissements', 0)
        
        # En-têtes
        headers = ['Nom', 'Type', 'Commune', 'Adresse', 'Téléphone', 'Email', 'Directeur']
        for col, header in enumerate(headers, 1):
            cell = ws_data.cell(row=1, column=col, value=header)
            cell.font = Font(bold=True, color='FFFFFF')
            cell.fill = PatternFill(start_color='3498DB', end_color='3498DB', fill_type='solid')
            cell.alignment = Alignment(horizontal='center')
            
        # Données
        for row, etablissement in enumerate(etablissements, 2):
            ws_data.cell(row=row, column=1, value=etablissement.nom)
            ws_data.cell(row=row, column=2, value=etablissement.type_etablissement)
            ws_data.cell(row=row, column=3, value=etablissement.commune)
            ws_data.cell(row=row, column=4, value=etablissement.adresse)
            ws_data.cell(row=row, column=5, value=etablissement.telephone)
            ws_data.cell(row=row, column=6, value=etablissement.email)
            ws_data.cell(row=row, column=7, value=etablissement.directeur)
            
        # Ajuster la largeur des colonnes
        for column in ws_data.columns:
            max_length = 0
            column = [cell for cell in column]
            for cell in column:
                try:
                    if len(str(cell.value)) > max_length:
                        max_length = len(str(cell.value))
                except:
                    pass
            adjusted_width = min(max_length + 2, 50)
            ws_data.column_dimensions[column[0].column_letter].width = adjusted_width
    
    def _add_personnel_to_excel(self, wb, personnel_list):
        """Ajouter les données de personnel à Excel"""
        # Feuille principale
        ws_data = wb.create_sheet('Personnel', 0)
        
        headers = ['Nom', 'Prénom', 'Genre', 'Fonction', 'Spécialité', 'Établissement', 'Téléphone', 'Email']
        for col, header in enumerate(headers, 1):
            cell = ws_data.cell(row=1, column=col, value=header)
            cell.font = Font(bold=True, color='FFFFFF')
            cell.fill = PatternFill(start_color='9B59B6', end_color='9B59B6', fill_type='solid')
            
        for row, person in enumerate(personnel_list, 2):
            ws_data.cell(row=row, column=1, value=person.nom)
            ws_data.cell(row=row, column=2, value=person.prenom)
            ws_data.cell(row=row, column=3, value=person.genre)
            ws_data.cell(row=row, column=4, value=person.fonction)
            ws_data.cell(row=row, column=5, value=person.specialite)
            ws_data.cell(row=row, column=6, value=person.etablissement.nom if person.etablissement else '')
            ws_data.cell(row=row, column=7, value=person.telephone)
            ws_data.cell(row=row, column=8, value=person.email)
    
    def cleanup_temp_files(self, max_age_hours=24):
        """Nettoyer les fichiers temporaires anciens"""
        import time
        current_time = time.time()
        
        for filename in os.listdir(self.temp_dir):
            filepath = os.path.join(self.temp_dir, filename)
            if os.path.isfile(filepath):
                file_age = current_time - os.path.getctime(filepath)
                if file_age > max_age_hours * 3600:  # Convertir en secondes
                    try:
                        os.remove(filepath)
                    except:
                        pass  # Ignore les erreurs de suppression
