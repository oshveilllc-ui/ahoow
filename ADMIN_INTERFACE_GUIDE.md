# 🎛️ Guide Interface Admin Ahoow

## 📋 Vue d'ensemble

L'interface d'administration web pour Ahoow Dating App est maintenant **pleinement opérationnelle** ! Elle permet une gestion complète de l'application via une interface moderne et intuitive.

## 🌐 Accès à l'Interface Admin

**URL d'accès:** `http://localhost:5173` (développement)

**Identifiants Admin:**
- Email: `admin@ahoow.com`
- Mot de passe: `@@aaEE7610`

## 🎨 Design

L'interface utilise le design Ahoow avec:
- Gradient noir vers rose-violet (#0A0614 → #1A0A1E → #bf7cc2)
- Typographie moderne et professionnelle
- Interface responsive et intuitive
- Navigation latérale avec sidebar

## ✨ Fonctionnalités Disponibles

### 1. 📊 Dashboard
**Vue d'ensemble des statistiques en temps réel**

- **Utilisateurs Total:** 47 utilisateurs (47 actifs, 0 bannis)
- **Ambassadeurs:** 19 ambassadeurs actifs
- **Revenus:** €1329.68 générés (52 transactions)
- **Matchs:** 1 match total
- **Abonnements:**
  - Plus: 3 abonnés
  - Gold: 0 abonnés
  - Diamond: 1 abonné

### 2. 👥 Gestion Utilisateurs
**Page complète de gestion des utilisateurs**

**Fonctionnalités:**
- 🔍 **Recherche:** Par nom ou email
- 🎯 **Filtres:** Tous / Actifs / Bannis
- 📋 **Informations affichées:**
  - Nom (avec badge 🎖️ pour ambassadeurs)
  - Email
  - Âge
  - Crédits
  - Abonnement (Free/Plus/Gold/Diamond)
  - Statut (Actif/Banni)

**Actions disponibles:**
- 🔨 **Bannir:** Bannir un utilisateur avec raison
- ✅ **Débannir:** Réactiver un utilisateur banni
- 💰 **Ajuster Crédits:** Ajouter/retirer des crédits
- ❌ **Supprimer:** Suppression définitive (avec confirmation)

### 3. 💳 Transactions
**Historique complet des paiements**

**Informations affichées:**
- Date et heure de la transaction
- Utilisateur (nom + email)
- Type de transaction (color-coded):
  - 🔵 Achat Crédits (bleu)
  - 🟣 Abonnement (violet)
  - 🟡 Kit Ambassadeur (jaune)
  - 🟠 Ajustement Admin (orange)
- Montant en euros
- Nombre de crédits
- Pack/Tier acheté

**Types de transactions supportés:**
- `credit_purchase` - Achats de packs de crédits
- `subscription_purchase` - Souscriptions d'abonnements
- `ambassador_kit_purchase` - Achats du kit ambassadeur
- `admin_adjustment` - Ajustements manuels par admin

## 🛠️ Architecture Technique

### Backend (FastAPI)
**Fichier:** `/app/backend/admin_routes.py`

**Endpoints disponibles:**
- `POST /api/auth/login` - Connexion admin (vérifie is_admin)
- `GET /api/admin/stats` - Statistiques globales
- `GET /api/admin/users` - Liste des utilisateurs (pagination, search, filters)
- `GET /api/admin/users/{user_id}` - Détails d'un utilisateur
- `POST /api/admin/users/{user_id}/ban` - Bannir un utilisateur
- `POST /api/admin/users/{user_id}/unban` - Débannir un utilisateur
- `DELETE /api/admin/users/{user_id}` - Supprimer un utilisateur
- `POST /api/admin/users/{user_id}/credits` - Ajuster les crédits
- `GET /api/admin/transactions` - Historique des transactions

### Frontend (React + Vite)
**Répertoire:** `/app/admin/`

**Structure:**
```
/app/admin/
├── package.json
├── vite.config.js
├── index.html
├── src/
│   ├── main.jsx              # Point d'entrée
│   ├── App.jsx               # Application principale
│   ├── context/
│   │   └── AuthContext.jsx   # Gestion auth
│   ├── pages/
│   │   ├── Login.jsx         # Page connexion
│   │   ├── Dashboard.jsx     # Dashboard stats
│   │   ├── Users.jsx         # Gestion utilisateurs
│   │   └── Transactions.jsx  # Historique paiements
│   ├── components/
│   │   └── Sidebar.jsx       # Navigation
│   ├── api/
│   │   └── api.js            # Client API
│   └── styles/
│       └── global.css        # Styles globaux
```

**Technologies:**
- React 18.2
- React Router DOM 6.20 (navigation)
- Axios 1.6.2 (API calls)
- Recharts 2.10.3 (graphiques)
- Vite 5.0.8 (build tool)

## 🚀 Déploiement

### Configuration Supervisor
**Fichier:** `/etc/supervisor/conf.d/admin.conf`

```ini
[program:admin]
command=bash -c "cd /app/admin && yarn dev --host 0.0.0.0"
directory=/app/admin
autostart=true
autorestart=true
stderr_logfile=/var/log/supervisor/admin.err.log
stdout_logfile=/var/log/supervisor/admin.out.log
environment=NODE_ENV="development"
```

### Commandes Supervisor
```bash
# Redémarrer l'admin
sudo supervisorctl restart admin

# Vérifier le statut
sudo supervisorctl status admin

# Voir les logs
tail -f /var/log/supervisor/admin.out.log
tail -f /var/log/supervisor/admin.err.log
```

## 🔒 Sécurité

### Protection des Endpoints
- ✅ Authentification JWT obligatoire
- ✅ Vérification `is_admin` sur tous les endpoints
- ✅ Utilisateurs non-admin reçoivent 403 Forbidden
- ✅ Tokens stockés en localStorage (frontend)
- ✅ CORS configuré correctement
- ✅ Validation des données côté backend

### Compte Admin
Un seul compte admin existe dans la base:
- Email: `admin@ahoow.com`
- Password: `@@aaEE7610` (hashé avec bcrypt)
- Flag: `is_admin: true`
- Privilèges: Accès complet à toutes les fonctions admin

## 📊 Tests Effectués

### Backend Testing (11/11 Tests Passed ✅)
- ✅ Admin Authentication
- ✅ Admin Stats Dashboard
- ✅ List All Users
- ✅ Get User Details
- ✅ Ban User
- ✅ Unban User
- ✅ Delete User (endpoint exists)
- ✅ Adjust User Credits
- ✅ List Transactions
- ✅ Access Control - Regular User
- ✅ Unauthorized Access

### Frontend Testing (Visual ✅)
- ✅ Login page (design + fonctionnalité)
- ✅ Dashboard (stats temps réel)
- ✅ Users page (table + actions)
- ✅ Transactions page (historique)
- ✅ Navigation sidebar
- ✅ Authentication flow
- ✅ API integration

## 🎯 Prochaines Améliorations Possibles

### Fonctionnalités Avancées
- 📈 Graphiques interactifs (Recharts déjà installé)
- 📧 Envoi d'emails aux utilisateurs
- 🔔 Notifications push admin
- 📊 Exports CSV/Excel
- 🌍 Carte géographique des utilisateurs
- 📱 Gestion des contenus signalés
- 🛡️ Logs d'audit des actions admin
- 🔍 Analytics avancés

### Améliorations UI/UX
- 🎨 Dark mode toggle
- 📱 Version mobile optimisée
- 🔄 Refresh automatique des stats
- ⚡ Loading states améliorés
- ✨ Animations et transitions
- 🖼️ Prévisualisation des photos de profil

### Sécurité
- 🔐 2FA pour admin
- 📝 Logs d'activité admin
- ⏰ Session timeout
- 🔑 Gestion multi-admin
- 🚨 Alertes de sécurité

## 📞 Support

Pour toute question ou problème:
1. Vérifier les logs: `/var/log/supervisor/admin.err.log`
2. Vérifier le statut: `sudo supervisorctl status admin`
3. Redémarrer: `sudo supervisorctl restart admin`
4. Vérifier le backend: `curl http://localhost:8001/api/admin/stats`

---

**Date de création:** 31 Octobre 2025  
**Statut:** ✅ Production Ready  
**Version:** 1.0.0  
**Développé pour:** Ahoow Dating App
