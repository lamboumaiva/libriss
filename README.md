Libriss
Libriss est une plateforme web de lecture et de distribution de livres numériques développée avec Django.
Elle permet aux lecteurs de découvrir des livres, de consulter leurs informations, de lire des ouvrages numériques et d'acheter des livres payants grâce à un système de portefeuille intégré.
La plateforme intègre également un espace destiné aux auteurs afin de leur permettre de publier leurs ouvrages et de gérer leur profil.
Projet en cours d'évolution — certaines fonctionnalités et parties de l'architecture sont encore en cours d'amélioration.
Fonctionnalités
Gestion des utilisateurs
•	Création de compte
•	Authentification / déconnexion
•	Utilisation d'un modèle utilisateur personnalisé basé sur AbstractUser
•	Gestion du statut auteur
•	Gestion des profils auteurs
•	Biographie et photo de profil auteur
Gestion des livres
Les utilisateurs ayant publié un livre peuvent gérer leurs ouvrages.
•	Publication d'un livre
•	Ajout d'une couverture
•	Ajout d'un fichier PDF
•	Description du livre
•	Prix du livre
•	Catégories
•	Tags
•	Modification d'un livre
•	Consultation des informations détaillées d'un livre
Recherche
Libriss propose une recherche permettant de retrouver des ouvrages ou des auteurs.
La recherche prend notamment en compte :
•	Le titre du livre
•	Le nom d'utilisateur de l'auteur
•	Le nom public de l'auteur
Une fonctionnalité d'autocomplete fournit également des suggestions pendant la recherche.
Système de notation
Les lecteurs peuvent attribuer une note comprise entre 1 et 5 étoiles.
Le système empêche un même utilisateur de noter plusieurs fois le même livre.
La plateforme calcule automatiquement la moyenne des notes d'un ouvrage.
Commentaires
Les utilisateurs autorisés peuvent commenter les livres.
Les droits de commentaire tiennent compte notamment :
•	du propriétaire du livre ;
•	du caractère gratuit du livre ;
•	de l'achat préalable du livre.
Achat de livres
Pour les ouvrages payants, Libriss intègre un système d'achat basé sur le portefeuille utilisateur.
Le processus comprend :
1.	Vérification de l'authentification.
2.	Vérification de l'existence d'un achat précédent.
3.	Vérification du solde du portefeuille.
4.	Débit du portefeuille.
5.	Enregistrement de l'achat.
6.	Ajout du livre à la bibliothèque de l'utilisateur.
Une contrainte d'unicité empêche également l'enregistrement de plusieurs achats pour un même utilisateur et un même livre.
Portefeuille électronique
Chaque utilisateur peut disposer d'un portefeuille permettant de gérer son solde.
Le système comprend :
•	Solde en FCFA ;
•	Historique des transactions ;
•	Dépôts ;
•	Transactions liées aux achats.
Paiement
L'intégration avec CinetPay permet d'initier le rechargement du portefeuille.
Le système prend en charge :
•	Initialisation du paiement ;
•	Redirection vers la page de paiement ;
•	URL de retour ;
•	Notification serveur ;
•	Vérification de signature HMAC ;
•	Protection contre le traitement d'une même transaction plusieurs fois.
Bibliothèque personnelle
Après l'achat d'un livre, celui-ci apparaît dans la bibliothèque personnelle du lecteur.
L'accès au fichier PDF est contrôlé afin de limiter le téléchargement aux :
•	livres gratuits ;
•	livres achetés par l'utilisateur.
Lecture numérique
Libriss intègre PDF.js pour permettre la lecture de documents PDF directement depuis l'application web.
Architecture du projet
Le projet suit une architecture Django organisée par domaines fonctionnels.
libriss/
│
├── accounts/              # Gestion des utilisateurs et authentification
│   ├── models.py
│   ├── forms.py
│   ├── views.py
│   └── urls.py
│
├── books/                 # Livres, auteurs, commentaires, notes...
│   ├── models.py
│   ├── forms.py
│   ├── views.py
│   ├── signals.py
│   └── urls.py
│
├── payments/              # Portefeuille et paiements
│   ├── models.py
│   ├── views.py
│   ├── utils.py
│   └── urls.py
│
├── core/                  # Pages et fonctionnalités générales
│
├── libriss/               # Configuration principale Django
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── templates/             # Templates HTML
├── static/                # CSS, JavaScript, PDF.js...
├── media/                 # Fichiers uploadés
│
└── manage.py
Modèle de données
Les principales entités de l'application sont :
CustomUser
    │
    ├── ProfileAuteur
    ├── Wallet
    ├── Purchase
    ├── Commentaire
    └── Note

Livre
    │
    ├── Categorie
    ├── Tag
    ├── Purchase
    ├── Commentaire
    └── Note

Wallet
    │
    └── Transaction
Cette séparation permet notamment de distinguer les responsabilités entre :
•	gestion des utilisateurs ;
•	gestion du contenu ;
•	gestion des achats ;
•	gestion financière.
Technologies utilisées
Technologie	Utilisation
Python	Langage principal
Django 5.2	Framework backend
SQLite	Base de données de développement
HTML5	Structure des pages
CSS3	Interface utilisateur
JavaScript	Interactions côté client
PDF.js	Lecture des PDF dans le navigateur
CinetPay API	Paiements / rechargement du portefeuille
Git & GitHub	Versionnement du projet

Sécurité et logique métier
Plusieurs mécanismes ont été mis en place au niveau de l'application :
•	Authentification Django ;
•	Protection des vues nécessitant une connexion avec login_required ;
•	Modèle utilisateur personnalisé ;
•	Contrôle de propriété lors de la modification d'un livre ;
•	Vérification des droits avant accès aux fichiers PDF ;
•	Vérification du solde avant achat ;
•	Contrainte d'unicité sur les achats ;
•	Contrainte d'unicité sur les notes ;
•	Vérification HMAC des notifications CinetPay ;
•	Protection contre le traitement multiple d'une transaction externe ;
•	Variables sensibles de paiement chargées depuis des variables d'environnement.
Installation
1. Cloner le repository
git clone https://github.com/VOTRE-USERNAME/libriss.git
cd libriss
2. Créer un environnement virtuel
Windows
python -m venv env
env\Scripts\activate
Linux / macOS
python3 -m venv env
source env/bin/activate
3. Installer les dépendances
Si un fichier requirements.txt est présent :
pip install -r requirements.txt
Sinon, installer au minimum les dépendances nécessaires au projet :
pip install django requests django-environ pillow
4. Configurer les variables d'environnement
Créer un fichier .env à la racine du projet :
CINETPAY_BASE_URL=...
CINETPAY_SITE_ID=...
CINETPAY_API_KEY=...
CINETPAY_NOTIFY_TOKEN=...
CINETPAY_NOTIFY_URL=...
Ne jamais publier les véritables clés API ou tokens sur GitHub.
5. Appliquer les migrations
python manage.py migrate
6. Créer un compte administrateur
python manage.py createsuperuser
7. Lancer le serveur
python manage.py runserver
L'application sera ensuite accessible à :
http://127.0.0.1:8000/

Utilisation
Lecteur
Un lecteur peut :
•	créer un compte ;
•	parcourir les livres ;
•	rechercher un ouvrage ou un auteur ;
•	consulter les détails d'un livre ;
•	noter et commenter les ouvrages auxquels il a accès ;
•	recharger son portefeuille ;
•	acheter des livres ;
•	retrouver ses achats dans sa bibliothèque ;
•	accéder à la lecture des livres autorisés.
Auteur
Un auteur peut :
•	créer son profil auteur ;
•	renseigner sa biographie ;
•	ajouter une photo ;
•	publier des livres ;
•	définir le prix d'un ouvrage ;
•	ajouter une couverture ;
•	associer des catégories et tags ;
•	modifier ses publications.
Tests
Le projet contient des modules de tests Django dans les différentes applications :
accounts/tests.py
books/tests.py
payments/tests.py
core/tests.py
Les tests peuvent être exécutés avec :
python manage.py test
Points techniques intéressants
Libriss a été conçu autour de plusieurs problématiques concrètes de développement web :
Gestion des rôles
Le système distingue le comportement d'un utilisateur classique et celui d'un utilisateur devenant auteur après publication d'un livre.
Contrôle d'accès aux ressources
L'accès aux fichiers numériques n'est pas simplement basé sur la présence d'une URL publique. La vue vérifie notamment si le livre est gratuit ou si l'utilisateur possède un achat valide.
Transactions externes
L'intégration CinetPay nécessite de gérer un échange entre l'application et un service externe, notamment :
Utilisateur
    ↓
Libriss
    ↓
CinetPay
    ↓
Paiement
    ↓
Notification serveur
    ↓
Vérification
    ↓
Crédit du portefeuille
Recherche dynamique
La fonctionnalité d'autocomplete utilise une réponse JSON générée côté serveur afin de proposer rapidement des livres et des auteurs correspondant à la saisie.
Améliorations prévues
Plusieurs évolutions peuvent être apportées au projet afin de le rapprocher d'une version production :
•	 Migration vers PostgreSQL
•	 Mise en place d'une API REST avec Django REST Framework
•	 Amélioration de la gestion des transactions financières
•	 Système de paiement et de versement aux auteurs plus complet
•	 Mise en place de tests unitaires et d'intégration plus poussés
•	 Gestion plus robuste des permissions
•	 Validation et modération des livres avant publication
•	 Système anti-fraude pour les transactions
•	 Notifications utilisateur
•	 Optimisation des requêtes ORM
•	 Déploiement cloud
•	 Stockage externe des fichiers PDF
•	 Amélioration de la sécurité des fichiers numériques
Objectif du projet
L'objectif de Libriss est de proposer une solution permettant de centraliser la découverte, la publication, la lecture et la commercialisation de livres numériques au sein d'une même plateforme.
Au-delà de l'interface utilisateur, le projet met en pratique plusieurs concepts importants du développement web backend :
•	conception de modèles relationnels ;
•	authentification ;
•	autorisation ;
•	gestion des fichiers ;
•	logique métier ;
•	paiements en ligne ;
•	transactions ;
•	intégration d'API tierces ;
•	recherche ;
•	traitement de données ;
•	architecture modulaire Django.
 Aperçu
![accueil](mesimages/accueil.png)
![connexion](mesimages/connexion.png)
![info](mesimages/info.png)
![profil](mesimages/profil.png)
Auteur
Lambou Tiayo Coreche Maiva
Développeuse spécialisée en développement web et génie logiciel.
Compétences mises en œuvre dans ce projet
Python · Django · SQLite · HTML · CSS · JavaScript · Git · GitHub · API REST/HTTP · Paiement en ligne
Licence
Ce projet est développé à des fins de démonstration et de portfolio.

