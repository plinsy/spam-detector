# 📧 Spam Detector - Détecteur de Messages Indésirables

![Python](https://img.shields.io/badge/Python-3.9+-blue)
![Machine Learning](https://img.shields.io/badge/ML-Scikit--learn-green)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-orange)
![Status](https://img.shields.io/badge/Status-Active-success)

Un projet complet de détection automatique de messages spam (indésirables) utilisant des techniques d'apprentissage automatique et de traitement du langage naturel (NLP).

## 📋 Table des Matières

- [À Propos](#à-propos)
- [Fonctionnalités](#fonctionnalités)
- [Technologies Utilisées](#technologies-utilisées)
- [Installation](#installation)
- [Utilisation](#utilisation)
- [Architecture du Projet](#architecture-du-projet)
- [Pipeline de Machine Learning](#pipeline-de-machine-learning)
- [Résultats et Performances](#résultats-et-performances)
- [Méthodologie](#méthodologie)
- [Structure des Données](#structure-des-données)
- [Contribution](#contribution)
- [Licence](#licence)

## 🎯 À Propos

Ce projet implémente un système intelligent de détection de spam capable d'identifier automatiquement les messages indésirables. Utilisant des algorithmes d'apprentissage automatique avancés et des techniques de traitement du langage naturel, le système peut analyser le contenu textuel des messages et prédire avec précision s'il s'agit de spam ou de messages légitimes (ham).

### Objectifs du Projet

- **Détection Automatique** : Identifier les messages spam avec une haute précision
- **Analyse Textuelle** : Extraire des caractéristiques pertinentes du texte
- **Performance Optimisée** : Minimiser les faux positifs et faux négatifs
- **Scalabilité** : Traiter efficacement de gros volumes de données

## ⭐ Fonctionnalités

- ✅ **Preprocessing Avancé** : Nettoyage et normalisation des données textuelles
- ✅ **Analyse Exploratoire** : Visualisations et statistiques détaillées
- ✅ **Extraction de Caractéristiques** : TF-IDF, Bag of Words, caractéristiques textuelles
- ✅ **Modèles Multiples** : Comparaison de différents algorithmes ML
- ✅ **Évaluation Complète** : Métriques de performance détaillées
- ✅ **Optimisation** : Tuning des hyperparamètres
- ✅ **Visualisations Interactives** : Graphiques et nuages de mots
- ✅ **Pipeline Complet** : De la collecte de données au déploiement

## 🛠 Technologies Utilisées

### Langages et Frameworks
- **Python 3.9+** - Langage principal
- **Jupyter Notebook** - Environnement de développement interactif

### Bibliothèques de Machine Learning
- **scikit-learn** - Algorithmes ML et évaluation
- **nltk** - Traitement du langage naturel
- **pandas** - Manipulation de données
- **numpy** - Calculs numériques

### Visualisation et Analyse
- **matplotlib** - Graphiques statiques
- **seaborn** - Visualisations statistiques
- **plotly** - Graphiques interactifs
- **wordcloud** - Nuages de mots

### Outils de Développement
- **black** - Formatage de code
- **flake8** - Analyse statique du code
- **pytest** - Tests unitaires

## 🚀 Installation

### Prérequis

- Python 3.9 ou supérieur
- pip (gestionnaire de paquets Python)
- Git

### Installation des Dépendances

1. **Cloner le repository**
```bash
git clone git@github.com:plinsy/spam-detector.git
cd spam-detector
```

2. **Créer un environnement virtuel (recommandé)**
```bash
python -m venv spam_detector_env
```

3. **Activer l'environnement virtuel**

Windows:
```bash
spam_detector_env\Scripts\activate
```

macOS/Linux:
```bash
source spam_detector_env/bin/activate
```

4. **Installer les dépendances**
```bash
pip install -r requirements.txt
```

5. **Télécharger les ressources NLTK**
```python
import nltk
nltk.download('stopwords')
nltk.download('punkt')
```

## 💻 Utilisation

### 🚀 Démarrage Rapide - Scripts Python

#### Test Rapide d'un Email
```bash
cd src
python spam_checker.py "Congratulations! You won $1000!"
# Sortie: 🚨 SPAM (Confidence: 85.0%)
```

#### Mode Interactif
```bash
python email_tester.py --interactive
# Interface interactive pour tester plusieurs emails
```

#### Test par Lot
```bash
python email_tester.py --file ../sample_emails.txt
# Teste tous les emails du fichier
```

#### Démonstration Complète
```bash
python demo.py --all
# Lance toutes les démonstrations
```

### 📓 Utilisation du Notebook

1. **Lancer Jupyter Notebook**
```bash
jupyter notebook
```

2. **Ouvrir le notebook principal**
```
notebooks/guides.ipynb
```

3. **Exécuter les cellules séquentiellement**

Le notebook contient le pipeline complet de machine learning :

1. **Chargement des données** - Import et exploration initiale
2. **Analyse exploratoire** - Statistiques et visualisations
3. **Preprocessing** - Nettoyage et préparation des données
4. **Extraction de caractéristiques** - Vectorisation du texte
5. **Entraînement des modèles** - Test de différents algorithmes
6. **Évaluation** - Métriques de performance et comparaisons
7. **Optimisation** - Tuning des hyperparamètres
8. **Export des modèles** - Sauvegarde pour production

### 🔧 Scripts Disponibles

| Script | Description | Usage |
|--------|-------------|-------|
| `spam_checker.py` | Vérificateur simple en une commande | `python spam_checker.py "email text"` |
| `email_tester.py` | Testeur avancé avec interface interactive | `python email_tester.py --interactive` |
| `quick_test.py` | Démo rapide avec heuristiques | `python quick_test.py` |
| `demo.py` | Démonstrations complètes | `python demo.py --all` |
| `train_models.py` | Entraînement des modèles ML | `python train_models.py` |
| `test_models.py` | Test avancé avec tous les modèles | `python test_models.py --interactive` |
| `simple_detector.py` | Interface simple pour production | `from simple_detector import detect_spam` |

## 📁 Architecture du Projet

```
spam-detector/
├── 📁 notebooks/
│   └── 📓 guides.ipynb          # Notebook principal avec le pipeline complet
├── 📁 data/
│   └── 📄 spam.csv              # Dataset d'exemple pour tests
├── 📁 src/                      # Scripts Python
│   ├── 📄 spam_checker.py       # ⭐ Vérificateur simple (recommandé)
│   ├── 📄 email_tester.py       # 🎮 Interface interactive complète
│   ├── 📄 quick_test.py         # 🚀 Test rapide avec heuristiques
│   ├── 📄 demo.py               # 📊 Démonstrations complètes
│   ├── 📄 train_models.py       # 🤖 Entraînement des modèles ML
│   ├── 📄 test_models.py        # 🧪 Test avancé multi-modèles
│   ├── 📄 simple_detector.py    # 🔧 Interface simple pour production
│   └── 📄 README.md             # Documentation des scripts
├── 📁 models/                   # Modèles sauvegardés (généré après entraînement)
│   ├── 📄 random_forest_model.pkl
│   ├── 📄 naive_bayes_model.pkl
│   ├── 📄 svm_model.pkl
│   ├── 📄 logistic_regression_model.pkl
│   ├── 📄 tfidf_vectorizer.pkl
│   └── 📄 model_comparison.json
├── 📄 sample_emails.txt         # Emails d'exemple pour tests
├── 📄 requirements.txt          # Dépendances Python
├── 📄 README.md                 # Documentation principale
└── 📄 .gitignore               # Fichiers à ignorer par Git
```

## 🎯 Exemples d'Utilisation Rapide

### Test Simple d'un Email
```python
# Option 1: Script en ligne de commande
python src/spam_checker.py "FREE iPhone! Click now!"
# Résultat: 🚨 SPAM (Confidence: 85.0%)

# Option 2: Script Python
from src.simple_detector import detect_spam
is_spam = detect_spam("Your email text here")
print(f"Is spam: {is_spam}")
```

### Interface Interactive
```python
# Lancer l'interface interactive
python src/email_tester.py --interactive

# Commandes disponibles:
# - Saisir du texte pour test
# - 'examples' - voir des exemples
# - 'history' - voir l'historique
# - 'stats' - voir les statistiques
# - 'quit' - quitter
```

### Test par Lot
```python
# Créer un fichier avec des emails (un par ligne)
python src/email_tester.py --file emails.txt

# Résultats sauvegardés automatiquement
```

## 🔬 Pipeline de Machine Learning

### 1. Collecte et Préparation des Données
- Import du dataset SMS Spam Collection
- Nettoyage des colonnes inutiles
- Vérification de la qualité des données

### 2. Analyse Exploratoire (EDA)
- **Distribution des classes** : Analyse du déséquilibre Ham/Spam
- **Caractéristiques textuelles** : Longueur, nombre de mots, phrases
- **Visualisations** : Histogrammes, box plots, graphiques en secteurs

### 3. Preprocessing du Texte
- **Normalisation** : Conversion en minuscules
- **Nettoyage** : Suppression de la ponctuation et caractères spéciaux
- **Tokenisation** : Division en mots
- **Suppression des stop words** : Élimination des mots non informatifs
- **Stemming** : Réduction des mots à leur racine

### 4. Extraction de Caractéristiques
- **TF-IDF Vectorization** : Importance terme-document
- **Bag of Words** : Représentation vectorielle simple
- **N-grams** : Bi-grammes et tri-grammes
- **Caractéristiques personnalisées** : Longueur, fréquences spéciales

### 5. Modélisation
- **Naive Bayes** : Baseline classifier
- **SVM (Support Vector Machine)** : Classification avec marge maximale
- **Random Forest** : Ensemble de trees
- **Logistic Regression** : Modèle linéaire probabiliste

### 6. Évaluation et Optimisation
- **Métriques** : Accuracy, Precision, Recall, F1-Score
- **Validation croisée** : K-fold cross-validation
- **Matrice de confusion** : Analyse des erreurs
- **Grid Search** : Optimisation des hyperparamètres

## 📊 Résultats et Performances

### Métriques de Performance Typiques

| Modèle | Accuracy | Precision | Recall | F1-Score |
|--------|----------|-----------|--------|----------|
| Naive Bayes | ~97% | ~96% | ~94% | ~95% |
| SVM | ~98% | ~97% | ~96% | ~96% |
| Random Forest | ~97% | ~95% | ~96% | ~95% |
| Logistic Regression | ~96% | ~95% | ~93% | ~94% |

### Points Forts du Système
- ✅ **Haute Précision** : Minimise les faux positifs
- ✅ **Bon Rappel** : Détecte la majorité des spams
- ✅ **Équilibre** : F1-Score élevé
- ✅ **Robustesse** : Performance consistante sur différents datasets

## 🧪 Méthodologie

### Approche Scientifique
1. **Recherche exploratoire** : Compréhension des données
2. **Hypothèses** : Formulation d'hypothèses sur les caractéristiques discriminantes
3. **Expérimentation** : Test systématique de différentes approches
4. **Validation** : Évaluation rigoureuse avec validation croisée
5. **Optimisation** : Amélioration itérative des performances

### Bonnes Pratiques Appliquées
- **Reproductibilité** : Seed fixé pour les résultats constants
- **Validation** : Division train/validation/test appropriée
- **Évitement du surapprentissage** : Régularisation et validation croisée
- **Documentation** : Code commenté et explications détaillées

## 📈 Structure des Données

### Dataset Source
- **Origine** : SMS Spam Collection Dataset
- **Taille** : ~5,574 messages
- **Classes** : 
  - `ham` : Messages légitimes (~87%)
  - `spam` : Messages indésirables (~13%)

### Caractéristiques des Messages Spam
- **Longueur** : Généralement plus courts que les messages légitimes
- **Vocabulaire** : Mots-clés caractéristiques (FREE, WIN, CALL, etc.)
- **Style** : Usage de majuscules, symboles, urgence

### Caractéristiques des Messages Ham
- **Contenu** : Conversations naturelles
- **Vocabulaire** : Langage quotidien et personnel
- **Style** : Ton conversationnel et décontracté

## 🤝 Contribution

### Comment Contribuer

1. **Fork** le repository
2. **Créer** une branche feature (`git checkout -b feature/AmazingFeature`)
3. **Commit** vos changements (`git commit -m 'Add some AmazingFeature'`)
4. **Push** vers la branche (`git push origin feature/AmazingFeature`)
5. **Ouvrir** une Pull Request

### Guidelines de Contribution

- **Code Style** : Suivre PEP 8 et utiliser Black pour le formatage
- **Documentation** : Commenter le code et mettre à jour la documentation
- **Tests** : Ajouter des tests pour les nouvelles fonctionnalités
- **Issues** : Vérifier les issues existantes avant d'en créer de nouvelles

### Idées d'Améliorations

- 🔄 **Modèles avancés** : Deep Learning avec LSTM/BERT
- 🌐 **API REST** : Déploiement avec Flask/FastAPI
- 📱 **Interface web** : Dashboard interactif avec Streamlit
- 🔍 **Analyse de sentiment** : Extension vers l'analyse d'émotions
- 🌍 **Support multilingue** : Détection de spam dans autres langues

## 📝 Licence

Ce projet est sous licence MIT. Voir le fichier `LICENSE` pour plus de détails.

## 👨‍💻 Auteur

**Votre Nom**
- GitHub: [@plinsy](https://github.com/plinsy)
- Email: plinsy2@gmail.com

## 🙏 Remerciements

- **UCI Machine Learning Repository** pour le dataset SMS Spam Collection
- **NLTK Team** pour les outils de traitement du langage naturel
- **Scikit-learn Contributors** pour les algorithmes de machine learning
- **Jupyter Project** pour l'environnement de développement interactif

---

⭐ **N'hésitez pas à donner une étoile si ce projet vous a été utile !**

📧 **Questions ou suggestions ?** Ouvrez une issue ou contactez-moi directement.

---

*Dernière mise à jour : Septembre 2025*
