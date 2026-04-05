# 🧪 Guide de Test - Nouvelles Fonctionnalités AHOOW

## 📱 URLs de l'application

### Application Mobile/Web
- **URL Preview** : https://dating-app-bugs-1.preview.emergentagent.com
- **Backend API** : https://dating-app-bugs-1.preview.emergentagent.com/api

---

## ✅ Test 1 : Écran Intentions de rencontre

### Étapes de test
1. **Créer un nouveau compte** ou **se connecter**
2. Si nouveau compte, compléter l'onboarding :
   - Étape 1 : Habitudes (tabac, alcool, sport, animaux)
   - Étape 2 : Intérêts
   - Étape 3 : Style de communication
3. **Vérifier** : Vous devez être redirigé vers l'écran **"Que recherchez-vous ?"**

### Points à vérifier ✓
- [ ] L'écran affiche 5 options d'intentions :
  - Relation sérieuse
  - Long terme
  - Court terme
  - Amitié
  - Je découvre
- [ ] Le design est professionnel (sans emojis dans les cartes)
- [ ] Les icônes sont présentes et claires
- [ ] La sélection fonctionne (card sélectionnée avec bordure violette)
- [ ] Le bouton "Continuer" est désactivé tant qu'aucune option n'est sélectionnée
- [ ] Après sélection et clic sur "Continuer", redirection vers la page Discover

### Résultat attendu
✅ L'intention sélectionnée est sauvegardée dans la base de données (champ `relationship_goal`)

---

## ✅ Test 2 : Filtres de distance et d'âge

### Étapes de test
1. **Aller sur la page Discover** (onglet principal)
2. **Cliquer** sur l'icône de filtres (⚙️) en haut à droite
3. **Modal de filtres** s'ouvre

### Points à vérifier ✓
- [ ] Le modal s'affiche avec un dégradé élégant
- [ ] **Slider de distance** :
  - Valeur par défaut : 50 km
  - Range : 1-200 km
  - La valeur s'affiche en temps réel lors du déplacement
- [ ] **Sliders d'âge** :
  - Âge minimum par défaut : 18 ans
  - Âge maximum par défaut : 50 ans
  - Les deux sliders sont indépendants
  - Impossible de mettre min > max
- [ ] Bouton "Réinitialiser" remet les valeurs par défaut
- [ ] Bouton "Appliquer les filtres" ferme le modal et recharge les profils

### Test avancé
1. Mettre la distance à 20 km
2. Mettre l'âge entre 25-35 ans
3. Appliquer les filtres
4. **Vérifier** : Les profils affichés respectent ces critères

### Résultat attendu
✅ Les profils sont filtrés selon les critères sélectionnés
✅ L'API `/api/discover` reçoit les paramètres `max_distance`, `min_age`, `max_age`

---

## ✅ Test 3 : Blocage de contacts

### Étapes de test
1. **Aller dans Paramètres** (onglet Profile puis Settings)
2. **Cliquer** sur "Utilisateurs bloqués"
3. La page des utilisateurs bloqués s'affiche

### Points à vérifier ✓
- [ ] Si aucun utilisateur bloqué : Message d'état vide avec icône ✅
- [ ] Le message explique ce qu'est le blocage
- [ ] Retour à la page précédente fonctionne

### Test du blocage
1. Depuis un profil utilisateur (page Discover ou Matches)
2. **Bloquer un utilisateur** (fonctionnalité déjà existante via modal de signalement)
3. **Vérifier** dans "Utilisateurs bloqués" que l'utilisateur apparaît

### Test du déblocage
1. Dans la liste des utilisateurs bloqués
2. **Cliquer** sur "Débloquer"
3. **Confirmer** dans la popup
4. **Vérifier** : L'utilisateur disparaît de la liste

### Résultat attendu
✅ L'utilisateur bloqué n'apparaît plus dans Discover
✅ Les matchs avec cet utilisateur sont supprimés
✅ Le déblocage fonctionne et l'utilisateur peut réapparaître dans Discover

---

## 🎨 Tests visuels

### Design général
- [ ] Les couleurs respectent la charte graphique AHOOW (violet #A78BFA)
- [ ] Les animations sont fluides
- [ ] Les transitions entre écrans sont naturelles
- [ ] Les boutons sont bien dimensionnés (taille tactile minimum 44px)
- [ ] Les textes sont lisibles

### Responsive
- [ ] Sur iPhone : L'interface s'adapte correctement
- [ ] Sur Android : L'interface s'adapte correctement
- [ ] Sur tablette : L'interface reste utilisable
- [ ] Sur Web : L'interface fonctionne (limitations sur les sliders acceptables)

---

**Bon test ! 🚀**
