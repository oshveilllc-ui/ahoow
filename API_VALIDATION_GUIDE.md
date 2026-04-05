# API DOCUMENTATION - AHOOW DATING APP
# Guide de référence pour éviter les erreurs 422 (Validation)

## TABLE DES MATIÈRES
1. [Modèles de Données](#modèles-de-données)
2. [Endpoints d'Authentification](#endpoints-dauthentification)
3. [Gestion des Erreurs](#gestion-des-erreurs)

---

## MODÈLES DE DONNÉES

### Gender (Enum)
Valeurs acceptées:
- `homme`
- `femme`
- `autre`

### Orientation (Enum)
Valeurs acceptées:
- `hetero`
- `homo`
- `bi`
- `pan`
- `asexual`
- `autre`

### SubscriptionTier (Enum)
Valeurs acceptées:
- `free`
- `plus`
- `gold`
- `diamond`

### AnnouncementType (Enum)
Valeurs acceptées:
- `info` - Information générale
- `warning` - Avertissement
- `promo` - Promotion
- `update` - Mise à jour de l'app
- `maintenance` - Maintenance

---

## ENDPOINTS D'AUTHENTIFICATION

### 1. POST /api/auth/send-verification-email

**Champs requis:**
```json
{
  "email": "string (format email valide)"
}
```

**Exemple valide:**
```json
{
  "email": "user@example.com"
}
```

**Erreurs possibles:**
- Email manquant → 422
- Format email invalide → 422

---

### 2. POST /api/auth/verify-email

**Champs requis:**
```json
{
  "email": "string (format email valide)",
  "code": "string (6 chiffres)"
}
```

**Exemple valide:**
```json
{
  "email": "user@example.com",
  "code": "123456"
}
```

**Erreurs possibles:**
- Email ou code manquant → 422
- Code invalide → 400

---

### 3. POST /api/auth/register

**Champs requis:**
```json
{
  "name": "string (non vide)",
  "email": "string (format email valide)",
  "password": "string (non vide)",
  "gender": "homme | femme | autre",
  "age": "integer (positif)",
  "orientation": "hetero | homo | bi | pan | asexual | autre",
  "referrer_code": "string | null (optionnel)"
}
```

**Exemple valide:**
```json
{
  "name": "Sophie Martin",
  "email": "sophie@example.com",
  "password": "SecurePass123!",
  "gender": "femme",
  "age": 28,
  "orientation": "hetero",
  "referrer_code": null
}
```

**Erreurs possibles:**
- Champ requis manquant → 422
- Gender invalide → 422 (doit être: homme, femme, ou autre)
- Orientation invalide → 422 (doit être: hetero, homo, bi, pan, asexual, autre)
- Age négatif ou non numérique → 422
- Email déjà existant → 400

---

### 4. POST /api/auth/login

**Champs requis:**
```json
{
  "email": "string (format email valide)",
  "password": "string (non vide)"
}
```

**Exemple valide:**
```json
{
  "email": "user@example.com",
  "password": "password123"
}
```

**Erreurs possibles:**
- Email ou password manquant → 422
- Credentials invalides → 401

---

### 5. POST /api/auth/forgot-password

**Champs requis:**
```json
{
  "email": "string (format email valide)"
}
```

**Exemple valide:**
```json
{
  "email": "user@example.com"
}
```

---

### 6. POST /api/auth/reset-password

**Champs requis:**
```json
{
  "code": "string (6 chiffres)",
  "new_password": "string (non vide)"
}
```

**Exemple valide:**
```json
{
  "code": "123456",
  "new_password": "NewSecurePass456!"
}
```

---

## ENDPOINTS PRINCIPAUX

### POST /api/swipe

**Champs requis:**
```json
{
  "target_user_id": "string (MongoDB ObjectId valide)",
  "direction": "left | right"
}
```

**Exemple valide:**
```json
{
  "target_user_id": "6907e92c2339864c002a251c",
  "direction": "right"
}
```

---

### POST /api/chat/send

**Champs requis:**
```json
{
  "match_id": "string (MongoDB ObjectId valide)",
  "text": "string (non vide)"
}
```

**Exemple valide:**
```json
{
  "match_id": "6907e92c2339864c002a251c",
  "text": "Salut ! Comment vas-tu ?"
}
```

**Erreurs possibles:**
- match_id invalide → 400
- Utilisateur pas dans le match → 403

---

## ENDPOINTS ADMIN

### POST /api/admin/announcements/send

**Champs requis:**
```json
{
  "title": "string (non vide)",
  "message": "string (non vide)",
  "type": "info | warning | promo | update | maintenance",
  "target_users": "array of user_ids | null"
}
```

**Exemple annonce générale:**
```json
{
  "title": "Bienvenue sur Ahoow !",
  "message": "Découvrez de nouvelles personnes près de chez vous",
  "type": "info",
  "target_users": null
}
```

**Exemple annonce ciblée:**
```json
{
  "title": "Profil vérifié",
  "message": "Votre profil a été vérifié avec succès",
  "type": "success",
  "target_users": ["6907e92c2339864c002a251c"]
}
```

---

## GESTION DES ERREURS

### Structure de réponse d'erreur 422

Quand une erreur de validation se produit, l'API retourne:

```json
{
  "detail": "Données invalides",
  "errors": [
    "Le champ 'password' est requis",
    "Le champ 'gender' est requis",
    "Le champ 'age' est requis"
  ],
  "fields": [
    "password",
    "gender",
    "age"
  ]
}
```

### Messages d'erreur personnalisés

| Type d'erreur | Message |
|--------------|---------|
| Champ manquant | "Le champ '{field}' est requis" |
| Enum invalide | "Valeur invalide pour '{field}'. Valeurs acceptées: [...]" |
| Email invalide | "Email invalide: {msg}" |
| Type invalide | "Type invalide pour '{field}': {msg}" |
| Valeur invalide | "Valeur invalide pour '{field}': {msg}" |

### Codes HTTP

| Code | Signification |
|------|--------------|
| 200 | Succès |
| 400 | Bad Request (données incorrectes mais valides) |
| 401 | Unauthorized (non authentifié) |
| 403 | Forbidden (pas les permissions) |
| 404 | Not Found (ressource introuvable) |
| 422 | Unprocessable Entity (validation échouée) |
| 500 | Internal Server Error |

---

## CONSEILS POUR ÉVITER LES ERREURS 422

1. **Vérifier tous les champs requis** avant d'envoyer la requête
2. **Utiliser les valeurs d'enum exactes** (sensible à la casse)
3. **Valider le format email** côté client avant envoi
4. **Vérifier les types de données** (string, integer, boolean)
5. **Lire les messages d'erreur** qui indiquent exactement le problème

---

## EXEMPLE DE VALIDATION CÔTÉ CLIENT (JavaScript)

```javascript
// Validation avant inscription
function validateRegistration(data) {
  const errors = [];
  
  // Champs requis
  if (!data.name) errors.push("Le nom est requis");
  if (!data.email) errors.push("L'email est requis");
  if (!data.password) errors.push("Le mot de passe est requis");
  if (!data.gender) errors.push("Le genre est requis");
  if (!data.age) errors.push("L'âge est requis");
  
  // Format email
  const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  if (data.email && !emailRegex.test(data.email)) {
    errors.push("Format d'email invalide");
  }
  
  // Valeurs d'enum
  const validGenders = ["homme", "femme", "autre"];
  if (data.gender && !validGenders.includes(data.gender)) {
    errors.push("Genre invalide. Valeurs acceptées: homme, femme, autre");
  }
  
  const validOrientations = ["hetero", "homo", "bi", "pan", "asexual", "autre"];
  if (data.orientation && !validOrientations.includes(data.orientation)) {
    errors.push("Orientation invalide");
  }
  
  // Age positif
  if (data.age && (data.age < 18 || data.age > 100)) {
    errors.push("Age doit être entre 18 et 100 ans");
  }
  
  return errors;
}

// Utilisation
const userData = {
  name: "Sophie",
  email: "sophie@example.com",
  password: "pass123",
  gender: "femme",
  age: 28,
  orientation: "hetero"
};

const validationErrors = validateRegistration(userData);
if (validationErrors.length > 0) {
  console.error("Erreurs de validation:", validationErrors);
} else {
  // Envoyer la requête
  fetch('/api/auth/register', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(userData)
  });
}
```

---

## SUPPORT

Pour toute question ou problème :
- Email: support@ahoow.com
- Admin: support@ahoow.com / @@aaEE7610

---

**Dernière mise à jour:** Janvier 2025  
**Version API:** 2.0
