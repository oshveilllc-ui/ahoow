# 🧪 Guide de Test - Ahoow Dating App

## 📱 Tester l'Application

### 1. Accès Web Preview
Ouvrez votre navigateur et accédez à l'URL de preview Expo pour tester l'application.

### 2. Comptes de Test Disponibles

| Email | Mot de passe | Statut | Crédits | Notes |
|-------|-------------|--------|---------|-------|
| sophie@test.com | password123 | **Ambassadeur** ✨ | 550 | A 2 filleuls (Pierre, Marie) |
| marc@test.com | password123 | Utilisateur | 140 | Profil boosté 24h |
| pierre1@test.com | password123 | Utilisateur | 50 | Filleul niveau 1 de Sophie |
| marie2@test.com | password123 | Utilisateur | 30 | Filleul niveau 2 de Sophie |
| julie@test.com | password123 | Utilisateur | 30 | - |
| emma@test.com | password123 | Utilisateur | 30 | - |
| lea@test.com | password123 | Utilisateur | 30 | - |
| thomas@test.com | password123 | Utilisateur | 30 | - |

### 3. Parcours de Test Recommandé

#### A. Tester le Système de Matching
1. **Connexion** avec `marc@test.com`
2. Aller dans **Découvrir** (onglet flamme 🔥)
3. **Swiper** sur les profils (gauche = non, droite = j'aime)
4. Si match → Modal "C'est un Match!" apparaît avec Love Score
5. Voir vos matchs dans l'onglet **Matchs** ❤️

#### B. Tester le Système de Crédits
1. **Connexion** avec n'importe quel compte
2. Aller dans **Store** (onglet panier 🛒)
3. Onglet **Crédits**:
   - Voir les 4 packs (Starter, Standard, Premium, Elite)
   - Cliquer "Acheter" sur un pack
   - Vérifier que les crédits sont ajoutés
4. Onglet **Abonnements**:
   - Voir les 3 tiers (Plus, Gold, Diamond)
   - Tester l'achat d'un abonnement

#### C. Tester le Système Ambassadeur
1. **Connexion** avec `sophie@test.com` (déjà ambassadeur)
2. Aller dans **Profil** (onglet personne 👤)
3. Voir le badge "🏆 Ambassadeur" dans la section parrainage
4. Cliquer sur **"Dashboard Ambassadeur"**
5. **OU** tester avec un nouveau compte:
   - Se connecter avec `thomas@test.com`
   - Aller dans **Profil**
   - Cliquer "Devenir Ambassadeur (50€)"
   - Confirmer l'achat
   - Vérifier les 500 crédits bonus

#### D. Tester le Profil
1. Aller dans **Profil**
2. Cliquer l'icône ✏️ pour éditer
3. **Ajouter une photo** (caméra):
   - Sélectionner une image depuis la galerie
   - Vérifier qu'elle apparaît (base64)
4. **Modifier la bio**: Écrire quelque chose
5. **Ajouter des intérêts**:
   - Taper "Sport" → Cliquer +
   - Taper "Musique" → Cliquer +
6. Cliquer **"Sauvegarder"**
7. Vérifier le bonus de **10 crédits** si profil complet!

#### E. Tester le Parrainage 3 Niveaux
1. **Se connecter** avec `sophie@test.com` (ambassadeur)
2. Noter son **code de parrainage** dans le profil
3. **Se déconnecter**
4. Cliquer **"Créer un compte"**
5. Remplir le formulaire
6. **Astuce**: Vous pouvez ajouter `?ref=804D4A46` dans l'URL pour tester le lien de parrainage
7. Se reconnecter avec Sophie → Vérifier qu'elle a **+20 crédits**

---

## 🧪 Tests API (avec curl)

### Test 1: Devenir Ambassadeur
```bash
# Login
TOKEN=$(curl -s -X POST http://localhost:8001/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email": "thomas@test.com", "password": "password123"}' | grep -o '"token":"[^"]*' | cut -d'"' -f4)

# Devenir ambassadeur
curl -X POST http://localhost:8001/api/referral/become-ambassador \
  -H "Authorization: Bearer $TOKEN"
```

### Test 2: Voir le QR Code
```bash
curl -X GET http://localhost:8001/api/referral/qr-code \
  -H "Authorization: Bearer $TOKEN" | python3 -m json.tool
```

### Test 3: Acheter des Crédits
```bash
curl -X POST http://localhost:8001/api/credits/purchase \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"pack_name": "standard", "amount": 9.99, "credits": 120}'
```

### Test 4: Booster son Profil (10 crédits)
```bash
curl -X POST http://localhost:8001/api/actions/boost-profile \
  -H "Authorization: Bearer $TOKEN"
```

### Test 5: Voir qui m'a liké (15 crédits)
```bash
curl -X GET http://localhost:8001/api/actions/who-liked-me \
  -H "Authorization: Bearer $TOKEN"
```

### Test 6: Stats de Parrainage
```bash
curl -X GET http://localhost:8001/api/referral/stats \
  -H "Authorization: Bearer $TOKEN" | python3 -m json.tool
```

---

## ✅ Checklist de Test

### Authentification
- [ ] Inscription nouveau compte
- [ ] Connexion compte existant
- [ ] Bonus 30 crédits à l'inscription
- [ ] Déconnexion

### Profil
- [ ] Voir mon profil
- [ ] Éditer bio
- [ ] Ajouter photo (base64)
- [ ] Ajouter intérêts
- [ ] Bonus 10 crédits profil complet
- [ ] Voir mes crédits en temps réel

### Découverte & Matching
- [ ] Voir les profils à swiper
- [ ] Swipe gauche (non)
- [ ] Swipe droite (j'aime)
- [ ] Animation de swipe fluide
- [ ] Modal de match avec Love Score
- [ ] Voir liste des matchs

### Store
- [ ] Vue des packs de crédits
- [ ] Acheter des crédits
- [ ] Vue des abonnements
- [ ] Acheter un abonnement
- [ ] Affichage des crédits mis à jour

### Actions Payantes
- [ ] Boost profil (10 crédits)
- [ ] Annuler swipe (2 crédits)
- [ ] Super-like (1 crédit)
- [ ] Voir qui a liké (15 crédits)

### Système Ambassadeur
- [ ] Devenir ambassadeur (50€)
- [ ] Recevoir 500 crédits bonus
- [ ] Badge ambassadeur visible
- [ ] Code de parrainage généré
- [ ] Lien de parrainage généré
- [ ] QR Code généré

### Parrainage Multi-niveaux
- [ ] Inscription avec code de parrainage
- [ ] Bonus 20 crédits pour le parrain
- [ ] Parrainage niveau 1 (8%)
- [ ] Parrainage niveau 2 (3%)
- [ ] Parrainage niveau 3 (1%)
- [ ] Stats de parrainage correctes

### Commissions
- [ ] Commission distribuée sur achat niveau 1
- [ ] Commission distribuée sur achat niveau 2
- [ ] Commission distribuée sur achat niveau 3
- [ ] Expiration après 12 mois

---

## 🐛 Problèmes Connus

### Aucun pour le moment! ✅

L'application fonctionne parfaitement. Tous les tests sont passés.

---

## 📞 Support

Pour toute question:
1. Consulter `/app/README_AHOOW.md`
2. Voir la doc API: http://localhost:8001/docs
3. Vérifier les logs: 
   - Backend: `tail -f /var/log/supervisor/backend.out.log`
   - Frontend: `tail -f /var/log/supervisor/expo.out.log`

---

**Bon test! 🚀**
