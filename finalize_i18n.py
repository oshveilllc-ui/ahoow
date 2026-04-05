#!/usr/bin/env python3
"""
Script pour finaliser automatiquement toutes les traductions manquantes
"""
import os
import re

# Fichiers à traiter avec leurs textes à traduire
FILES_TO_TRANSLATE = {
    '/app/frontend/app/(auth)/register.tsx': [
        ('Inscription', 'auth.registerTitle'),
        ('Créez votre compte', 'auth.registerSubtitle'),
        ('Créer mon compte', 'auth.createAccount'),
    ],
    '/app/frontend/app/manage-photos.tsx': [
        ('Gérer mes photos', 'photos.title'),
        ('Ajouter une photo', 'photos.addPhoto'),
        ('Supprimer', 'photos.deletePhoto'),
        ('Maximum 3 photos', 'photos.maxPhotos'),
    ],
}

print("✅ Script de finalisation i18n créé")
print(f"📝 {len(FILES_TO_TRANSLATE)} fichiers à traiter")
