# 🔧 Guide de Configuration Facebook OAuth

## Problème
L'erreur "Impossible de charger cette URL" signifie que le domaine de redirection n'est pas configuré dans Facebook.

## Solution - Étapes de Configuration

### 1️⃣ Accéder à votre App Facebook
- URL : https://developers.facebook.com/apps/812853624973192/

### 2️⃣ Paramètres de Base
Allez dans **Paramètres > Général** et configurez :

| Champ | Valeur |
|-------|--------|
| **Domaines de l'application** | `matchapp-refresh.preview.emergentagent.com` |
| **URL de la politique de confidentialité** | `https://dating-app-bugs-1.preview.emergentagent.com/legal/privacy-policy` |
| **URL des conditions d'utilisation** | `https://dating-app-bugs-1.preview.emergentagent.com/legal/terms-of-service` |
| **URL de suppression des données** | `https://dating-app-bugs-1.preview.emergentagent.com/legal/data-deletion` |

### 3️⃣ Configurer Facebook Login
1. Dans le menu de gauche, cliquez sur **Produits**
2. Si "Facebook Login" n'est pas là, cliquez **"+ Ajouter un produit"** et ajoutez-le
3. Cliquez sur **Facebook Login > Paramètres**
4. Ajoutez dans **"URI de redirection OAuth valides"** :

```
https://dating-app-bugs-1.preview.emergentagent.com/auth/facebook/callback
```

### 4️⃣ Mode de l'Application
- Pour les tests : Laissez en mode **"Développement"**
- Pour la production : Passez en mode **"Live"** (nécessite vérification)

### 5️⃣ Permissions Requises
Dans **Examen des applications > Autorisations et fonctionnalités**, assurez-vous d'avoir :
- ✅ `public_profile` (par défaut)
- ✅ `email` (par défaut)

## Capture d'écran des paramètres OAuth

```
┌─────────────────────────────────────────────────────────┐
│ Facebook Login > Paramètres                              │
├─────────────────────────────────────────────────────────┤
│                                                          │
│ URI de redirection OAuth valides:                        │
│ ┌─────────────────────────────────────────────────────┐ │
│ │ https://dating-app-bugs-1.preview.emergentagent.com/ │ │
│ │ auth/facebook/callback                              │ │
│ └─────────────────────────────────────────────────────┘ │
│                                                          │
│ [+ Ajouter une autre URI]                                │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

## Après Configuration
1. **Enregistrez** les modifications
2. **Attendez** quelques minutes (propagation)
3. **Testez** à nouveau la connexion Facebook dans l'app

## En cas de problème persistant
- Vérifiez que l'URL est exactement la même (pas d'espace, pas de slash final différent)
- Videz le cache du navigateur
- Essayez en navigation privée
