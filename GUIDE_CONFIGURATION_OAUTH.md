# 🔐 Guide de Configuration OAuth - Facebook & Apple Sign-In

## 📋 Table des Matières
1. [Configuration Facebook Login](#configuration-facebook-login)
2. [Configuration Apple Sign-In](#configuration-apple-sign-in)
3. [Configuration app.json](#configuration-appjson)
4. [Activation du Code OAuth](#activation-du-code-oauth)
5. [Tests](#tests)
6. [Troubleshooting](#troubleshooting)

---

## 🔵 Configuration Facebook Login

### Étape 1 : Créer une Application Facebook

1. **Accédez à Facebook Developers**
   - URL : https://developers.facebook.com/apps
   - Connectez-vous avec votre compte Facebook

2. **Créer une nouvelle application**
   - Cliquez sur "Créer une app"
   - Type : "Consommateur"
   - Nom de l'app : "AHOOW Dating App"
   - Email de contact : votre email professionnel
   - Cliquez sur "Créer une app"

3. **Configurer Facebook Login**
   - Dans le tableau de bord, cherchez "Facebook Login"
   - Cliquez sur "Configurer"
   - Sélectionnez la plateforme : **"iOS"** et **"Android"**

### Étape 2 : Obtenir les Identifiants

1. **App ID**
   - Visible en haut du tableau de bord
   - Format : `123456789012345`
   - **Copier et sauvegarder**

2. **App Secret**
   - Paramètres → Paramètres de base
   - Cliquez sur "Afficher" à côté de "Clé secrète de l'app"
   - **Copier et sauvegarder** (gardez-le CONFIDENTIEL)

### Étape 3 : Configurer les URI de Redirection OAuth

1. **Allez dans "Facebook Login" → "Paramètres"**

2. **URI de redirection OAuth valides** (ajoutez toutes ces URIs) :
   ```
   https://dating-app-bugs-1.preview.emergentagent.com/
   exp://localhost:19000
   exp://localhost:8081
   https://auth.expo.io/@VOTRE_USERNAME/ahoow
   ```
   
   Remplacez `VOTRE_USERNAME` par votre username Expo.

3. **Enregistrez les modifications**

### Étape 4 : Configurer les Permissions

1. **Allez dans "Autorisations et fonctionnalités"**

2. **Demandez les permissions suivantes** :
   - ✅ `email` (Approuvée par défaut)
   - ✅ `public_profile` (Approuvée par défaut)
   - ⏳ `user_birthday` (Nécessite révision Facebook)
   - ⏳ `user_gender` (Nécessite révision Facebook)

3. **Pour production** : Soumettez votre app pour révision
   - Cliquez sur "Demander l'autorisation"
   - Expliquez pourquoi vous avez besoin de ces permissions
   - Fournissez des captures d'écran de votre app

### Étape 5 : Activer le Mode Production

1. **En haut du tableau de bord** : Mode "Développement"
2. **Basculez vers "Production"** quand vous êtes prêt
3. ⚠️ **Important** : En mode développement, seuls les testeurs et admins peuvent se connecter

---

## 🍎 Configuration Apple Sign-In

### Étape 1 : Apple Developer Account

1. **Compte requis** : Apple Developer Program (99$/an)
   - URL : https://developer.apple.com/programs/

2. **Se connecter à Apple Developer Console**
   - URL : https://developer.apple.com/account/

### Étape 2 : Configurer Sign in with Apple

1. **Allez dans "Certificates, Identifiers & Profiles"**

2. **Créer un App ID**
   - Cliquez sur "Identifiers" → "+"
   - Sélectionnez "App IDs"
   - Description : "AHOOW Dating App"
   - Bundle ID : `com.votre-entreprise.ahoow` (explicite)
   - ✅ Cochez "Sign in with Apple"
   - Enregistrez

3. **Créer un Services ID** (Pour web/Android)
   - Cliquez sur "Identifiers" → "+"
   - Sélectionnez "Services IDs"
   - Description : "AHOOW Web Login"
   - Identifier : `com.votre-entreprise.ahoow.service`
   - ✅ Cochez "Sign in with Apple"
   - Cliquez sur "Configure"
   - **Primary App ID** : Sélectionnez votre App ID créé précédemment
   - **Web Domain** : `ahoow-i18n.preview.emergentagent.com`
   - **Return URLs** : `https://dating-app-bugs-1.preview.emergentagent.com/auth/apple/callback`
   - Enregistrez

### Étape 3 : Créer une Clé (Pour vérification JWT)

1. **Allez dans "Keys" → "+"**
   - Key Name : "AHOOW Sign in with Apple Key"
   - ✅ Cochez "Sign in with Apple"
   - Configure → Sélectionnez votre Primary App ID
   - Enregistrez

2. **Télécharger la clé** (fichier .p8)
   - ⚠️ **IMPORTANT** : Vous ne pouvez télécharger qu'UNE SEULE FOIS
   - Sauvegardez en lieu sûr
   - Notez le **Key ID** (ex: `AB12CD34EF`)

3. **Notez votre Team ID**
   - Visible en haut à droite du Developer Portal
   - Format : `A1B2C3D4E5`

### Étape 4 : Configurer dans app.json (iOS)

Pour iOS natif, la configuration se fait automatiquement si le App ID est correctement configuré avec Sign in with Apple capability.

---

## ⚙️ Configuration app.json

### Ouvrez `/app/frontend/app.json`

Ajoutez les configurations suivantes :

```json
{
  "expo": {
    "name": "AHOOW",
    "slug": "ahoow",
    
    // ... (autres configurations existantes)
    
    // FACEBOOK LOGIN
    "facebookScheme": "fbVOTRE_APP_ID",
    "facebookAppId": "VOTRE_APP_ID",
    "facebookDisplayName": "AHOOW",
    
    // IOS CONFIGURATION
    "ios": {
      "bundleIdentifier": "com.votre-entreprise.ahoow",
      "usesAppleSignIn": true,
      "infoPlist": {
        "CFBundleURLTypes": [
          {
            "CFBundleURLSchemes": ["fbVOTRE_APP_ID"]
          }
        ],
        "FacebookAppID": "VOTRE_APP_ID",
        "FacebookDisplayName": "AHOOW",
        "LSApplicationQueriesSchemes": ["fbapi", "fb-messenger-share-api"]
      }
    },
    
    // ANDROID CONFIGURATION
    "android": {
      "package": "com.votre-entreprise.ahoow",
      "permissions": ["INTERNET"]
    },
    
    // PLUGINS
    "plugins": [
      [
        "expo-apple-authentication"
      ],
      [
        "expo-facebook",
        {
          "appID": "VOTRE_APP_ID",
          "clientToken": "VOTRE_CLIENT_TOKEN",
          "displayName": "AHOOW",
          "isAutoInitEnabled": true,
          "iosUserTrackingPermission": "Cette app utilise les données pour vous offrir une meilleure expérience de rencontre."
        }
      ]
    ]
  }
}
```

**Remplacez** :
- `VOTRE_APP_ID` par votre Facebook App ID
- `VOTRE_CLIENT_TOKEN` par votre Facebook Client Token
- `com.votre-entreprise.ahoow` par votre Bundle ID

---

## 🔓 Activation du Code OAuth

### Fichier : `/app/frontend/src/components/SocialAuthButtons.tsx`

#### Étape 1 : Installer le package Facebook

```bash
cd /app/frontend
npx expo install expo-facebook
```

#### Étape 2 : Décommenter et compléter le code Facebook

Remplacez la fonction `handleFacebookLogin` par :

```typescript
import * as Facebook from 'expo-facebook';

const handleFacebookLogin = async () => {
  setLoadingFacebook(true);
  
  try {
    // Initialize Facebook SDK
    await Facebook.initializeAsync({
      appId: 'VOTRE_APP_ID', // Mettez votre App ID ici
    });
    
    // Request Facebook Login
    const { type, token } = await Facebook.logInWithReadPermissionsAsync({
      permissions: ['public_profile', 'email', 'user_birthday', 'user_gender'],
    });
    
    if (type === 'success' && token) {
      // Send token to backend
      const response = await apiClient.post('/auth/facebook', {
        facebook_token: token,
      });
      
      if (response.data.token) {
        // Save token
        await AsyncStorage.setItem('authToken', response.data.token);
        
        // Update auth context
        if (login) {
          await login(response.data.token, response.data.user);
        }
        
        // Call success callback
        if (onSuccess) {
          onSuccess();
        }
      }
    }
  } catch (error: any) {
    console.error('Facebook login error:', error);
    Alert.alert(
      'Erreur',
      error.response?.data?.detail || 'Impossible de se connecter avec Facebook'
    );
  } finally {
    setLoadingFacebook(false);
  }
};
```

---

## 🧪 Tests

### Test 1 : Apple Sign-In (iOS)

1. **Ouvrir l'app sur iOS 13+ ou simulateur**
2. **Page Login/Register** → Cliquer sur "Se connecter avec Apple"
3. **Popup Apple native** apparaît
4. **Sélectionner un compte** Apple
5. **Vérifier** : Redirection vers Discover après login
6. **Vérifier DB** : Nouveau user créé avec `apple_id`

### Test 2 : Facebook Login

1. **Ouvrir l'app** (iOS ou Android)
2. **Page Login/Register** → Cliquer sur "Se connecter avec Facebook"
3. **Popup Facebook** apparaît
4. **Se connecter** avec compte Facebook
5. **Autoriser** les permissions demandées
6. **Vérifier** : Redirection vers Discover après login
7. **Vérifier DB** : Nouveau user créé avec `facebook_id`, photo importée

### Test 3 : Liaison de Comptes

1. **Créer compte** avec email : test@example.com
2. **Se déconnecter**
3. **Se connecter avec Facebook** utilisant même email : test@example.com
4. **Vérifier DB** : Même user, maintenant avec `facebook_id` ajouté

---

## 🐛 Troubleshooting

### Problème : "App ID not found"
**Solution** : Vérifiez que l'App ID est correctement ajouté dans app.json et que vous avez rebuild l'app (`expo prebuild --clean`)

### Problème : "Invalid OAuth redirect URI"
**Solution** : Ajoutez toutes les URIs possibles dans Facebook Developer Console (voir Étape 3)

### Problème : "Sign in with Apple not available"
**Solution** : 
- Vérifiez iOS version (13+ requis)
- Vérifiez que `usesAppleSignIn: true` est dans app.json
- Rebuild avec `expo prebuild --clean`

### Problème : "Token verification failed"
**Solution** : 
- Facebook : Vérifiez que l'App est en mode "Production" ou l'utilisateur est testeur
- Apple : Vérifiez les configurations Bundle ID et Services ID

### Problème : "User can't be created"
**Solution** : Vérifiez les logs backend pour voir l'erreur exacte. Souvent : email manquant ou invalide.

---

## 📊 Checklist Finale

### Configuration Facebook
- [ ] App Facebook créée
- [ ] App ID et App Secret copiés
- [ ] URI de redirection OAuth configurées
- [ ] Permissions demandées (email, public_profile, user_birthday, user_gender)
- [ ] App en mode Production (ou utilisateur est testeur)
- [ ] app.json configuré avec Facebook App ID
- [ ] Code OAuth décommenté dans SocialAuthButtons.tsx
- [ ] Package expo-facebook installé

### Configuration Apple
- [ ] Apple Developer Account actif
- [ ] App ID créé avec Sign in with Apple capability
- [ ] Services ID créé et configuré
- [ ] Clé (.p8) téléchargée et Key ID noté
- [ ] Team ID noté
- [ ] app.json configuré avec usesAppleSignIn: true
- [ ] Bundle ID correct dans app.json

### Tests
- [ ] Apple Sign-In testé sur iOS 13+
- [ ] Facebook Login testé sur iOS/Android
- [ ] Création de compte fonctionne
- [ ] Liaison de comptes existants fonctionne
- [ ] Photos de profil importées depuis Facebook
- [ ] Crédits correctement attribués selon genre

---

## 🎯 Support

**Backend API :**
- Endpoints : `/api/auth/facebook`, `/api/auth/apple`
- Tests : 100% passés (11/11)
- Logs : Vérifier `/var/log/supervisor/backend.err.log`

**Frontend :**
- Composant : `/app/frontend/src/components/SocialAuthButtons.tsx`
- Pages : `login.tsx`, `register.tsx`

**Documentation Facebook :**
- https://developers.facebook.com/docs/facebook-login/

**Documentation Apple :**
- https://developer.apple.com/sign-in-with-apple/

---

✅ **Une fois toutes les étapes complétées, l'authentification sociale sera 100% fonctionnelle !** 🚀
