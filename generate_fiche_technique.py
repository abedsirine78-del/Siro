#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from datetime import datetime

# Create PDF
pdf_filename = "/vercel/sandbox/fiche_technique_radiologie.pdf"
doc = SimpleDocTemplate(pdf_filename, pagesize=A4,
                        rightMargin=2*cm, leftMargin=2*cm,
                        topMargin=2*cm, bottomMargin=2*cm)

# Container for the 'Flowable' objects
elements = []

# Define styles
styles = getSampleStyleSheet()

# Custom styles
title_style = ParagraphStyle(
    'CustomTitle',
    parent=styles['Heading1'],
    fontSize=18,
    textColor=colors.HexColor('#1a5490'),
    spaceAfter=30,
    alignment=TA_CENTER,
    fontName='Helvetica-Bold'
)

heading_style = ParagraphStyle(
    'CustomHeading',
    parent=styles['Heading2'],
    fontSize=14,
    textColor=colors.HexColor('#2c5aa0'),
    spaceAfter=12,
    spaceBefore=12,
    fontName='Helvetica-Bold'
)

subheading_style = ParagraphStyle(
    'CustomSubHeading',
    parent=styles['Heading3'],
    fontSize=12,
    textColor=colors.HexColor('#d9534f'),
    spaceAfter=10,
    spaceBefore=10,
    fontName='Helvetica-Bold'
)

normal_style = ParagraphStyle(
    'CustomNormal',
    parent=styles['Normal'],
    fontSize=10,
    spaceAfter=6,
    alignment=TA_JUSTIFY,
    fontName='Helvetica'
)

bullet_style = ParagraphStyle(
    'CustomBullet',
    parent=styles['Normal'],
    fontSize=10,
    spaceAfter=4,
    leftIndent=20,
    fontName='Helvetica'
)

# Title
elements.append(Paragraph("FICHE TECHNIQUE", title_style))
elements.append(Paragraph("Étude Dynamique Radiologique du Rachis", heading_style))
elements.append(Spacer(1, 0.5*cm))

# Date
date_text = f"<i>Date: {datetime.now().strftime('%d/%m/%Y')}</i>"
elements.append(Paragraph(date_text, normal_style))
elements.append(Spacer(1, 0.5*cm))

# Introduction
elements.append(Paragraph("1. OBJECTIF DE L'EXAMEN", heading_style))
intro_text = """
L'étude dynamique radiologique du rachis permet d'évaluer la mobilité vertébrale et de détecter 
d'éventuelles instabilités ou limitations de mouvement. Cet examen est particulièrement utile pour 
l'analyse des pathologies dégénératives, traumatiques ou post-opératoires.
"""
elements.append(Paragraph(intro_text, normal_style))
elements.append(Spacer(1, 0.3*cm))

# Indications
elements.append(Paragraph("2. INDICATIONS CLINIQUES", heading_style))
indications = [
    "Suspicion d'instabilité vertébrale",
    "Évaluation pré-opératoire",
    "Suivi post-opératoire (arthrodèse, prothèse discale)",
    "Douleurs rachidiennes chroniques",
    "Limitation de mobilité",
    "Traumatisme vertébral",
    "Pathologies dégénératives (spondylolisthésis, discopathie)"
]
for indication in indications:
    elements.append(Paragraph(f"• {indication}", bullet_style))
elements.append(Spacer(1, 0.3*cm))

# Technique
elements.append(Paragraph("3. TECHNIQUE D'EXAMEN", heading_style))
technique_text = """
L'examen se réalise en position debout ou assise selon la région étudiée. Le patient effectue 
des mouvements de flexion et d'extension maximales sous contrôle radiographique.
"""
elements.append(Paragraph(technique_text, normal_style))
elements.append(Spacer(1, 0.2*cm))

# Incidences complémentaires
elements.append(Paragraph("4. INCIDENCES COMPLÉMENTAIRES", subheading_style))
elements.append(Spacer(1, 0.2*cm))

# Étude dynamique
elements.append(Paragraph("<b>Étude dynamique de face et de profil :</b>", normal_style))
elements.append(Paragraph("Bassin et hanche bloqués par une sangle puis réalisation de clichés successifs", bullet_style))
elements.append(Spacer(1, 0.2*cm))

# De face
elements.append(Paragraph("<b>De face :</b> en position neutre", normal_style))
elements.append(Paragraph("• En flexion latérale droite, puis gauche", bullet_style))
elements.append(Spacer(1, 0.2*cm))

# De profil
elements.append(Paragraph("<b>De profil :</b> en position neutre", normal_style))
elements.append(Paragraph("• En hyper-flexion (debout de profil, le tronc fléchi au maximum)", bullet_style))
elements.append(Paragraph("• En hyper-extension (debout de profil, le tronc penché en arrière)", bullet_style))
elements.append(Spacer(1, 0.5*cm))

# Positions et résultats
elements.append(Paragraph("5. POSITIONS ET RÉSULTATS", heading_style))
elements.append(Spacer(1, 0.2*cm))

# Hyperflexion
elements.append(Paragraph("<b>Position et résultat hyperflexion :</b>", subheading_style))
hyperflexion_text = """
En hyperflexion, le patient penche le tronc vers l'avant au maximum. Cette position permet 
d'évaluer l'ouverture des espaces intervertébraux postérieurs et la mobilité en flexion. 
Sur le cliché radiologique, on observe une augmentation de l'espace entre les apophyses 
épineuses et une fermeture relative des espaces discaux antérieurs.
"""
elements.append(Paragraph(hyperflexion_text, normal_style))
elements.append(Spacer(1, 0.3*cm))

# Hyperextension
elements.append(Paragraph("<b>Position et résultat hyperextension :</b>", subheading_style))
hyperextension_text = """
En hyperextension, le patient penche le tronc vers l'arrière au maximum. Cette position 
permet d'évaluer la fermeture des espaces intervertébraux postérieurs et la mobilité en 
extension. Sur le cliché radiologique, on observe un rapprochement des apophyses épineuses 
et une ouverture relative des espaces discaux antérieurs.
"""
elements.append(Paragraph(hyperextension_text, normal_style))
elements.append(Spacer(1, 0.5*cm))

# Critères d'analyse
elements.append(Paragraph("6. CRITÈRES D'ANALYSE", heading_style))
criteres = [
    "<b>Amplitude de mouvement :</b> Mesure de l'angle de flexion/extension entre les vertèbres",
    "<b>Alignement vertébral :</b> Recherche de glissement vertébral (spondylolisthésis)",
    "<b>Espaces discaux :</b> Évaluation de la hauteur et de la mobilité discale",
    "<b>Instabilité :</b> Déplacement vertébral > 3-4 mm ou angulation > 10-15°",
    "<b>Blocage :</b> Absence ou limitation importante de mobilité segmentaire"
]
for critere in criteres:
    elements.append(Paragraph(f"• {critere}", bullet_style))
elements.append(Spacer(1, 0.5*cm))

# Contre-indications
elements.append(Paragraph("7. CONTRE-INDICATIONS", heading_style))
contre_indications = [
    "Traumatisme vertébral récent non stabilisé",
    "Douleur aiguë intense limitant les mouvements",
    "Suspicion de fracture instable",
    "Grossesse (en raison de l'irradiation)",
    "Impossibilité de réaliser les mouvements demandés"
]
for ci in contre_indications:
    elements.append(Paragraph(f"• {ci}", bullet_style))
elements.append(Spacer(1, 0.5*cm))

# Radioprotection
elements.append(Paragraph("8. RADIOPROTECTION", heading_style))
radioprotection_text = """
L'examen doit être justifié et optimisé selon le principe ALARA (As Low As Reasonably Achievable). 
Utilisation de paramètres d'exposition adaptés et limitation du nombre de clichés au strict nécessaire.
"""
elements.append(Paragraph(radioprotection_text, normal_style))
elements.append(Spacer(1, 0.5*cm))

# Compte-rendu
elements.append(Paragraph("9. ÉLÉMENTS DU COMPTE-RENDU", heading_style))
compte_rendu = [
    "Description de la qualité technique des clichés",
    "Analyse de l'alignement vertébral en position neutre",
    "Mesure des amplitudes de mouvement en flexion/extension",
    "Recherche d'instabilité ou de glissement vertébral",
    "Évaluation des espaces discaux et articulaires",
    "Conclusion sur la mobilité segmentaire et présence/absence d'instabilité"
]
for element in compte_rendu:
    elements.append(Paragraph(f"• {element}", bullet_style))
elements.append(Spacer(1, 0.5*cm))

# Footer
elements.append(Spacer(1, 1*cm))
footer_style = ParagraphStyle(
    'Footer',
    parent=styles['Normal'],
    fontSize=8,
    textColor=colors.grey,
    alignment=TA_CENTER,
    fontName='Helvetica-Oblique'
)
elements.append(Paragraph("_______________________________________________", footer_style))
elements.append(Paragraph("Document à usage professionnel - Fiche technique radiologie", footer_style))

# Build PDF
doc.build(elements)

print(f"✓ PDF généré avec succès: {pdf_filename}")
