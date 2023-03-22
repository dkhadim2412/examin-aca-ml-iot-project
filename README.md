# 2023-ml-iot-m2-G4

<img src="https://drive.google.com/uc?export=view&id=10wDrQFzxIA3c_PzS0-cjUwGKSKaHhHt5" height="500px" /> 

## Présentation

EXAM'IN est une application de surveillance d'examen en ligne innovante qui permet aux examinateurs de proposer des examens en ligne pour les candidats. Cette application se compose d'une application web et d'une application mobile pour permettre aux examinateurs et aux candidats d'y accéder facilement depuis n'importe quel appareil connecté au système.

L'application web fonctionne également comme un serveur pour stocker et traiter les données des examens et des candidats. Les examinateurs peuvent créer des examens personnalisés avec des questions variées et différentes options de réponse. Ils peuvent également définir les règles pour la durée de l'examen et les restrictions d'accès aux ressources externes pendant l'examen.

Les candidats peuvent se connecter à l'application pour accéder à l'examen et répondre aux questions. L'application surveille activement les candidats pendant l'examen et utilise une variété de techniques pour détecter les cas de tricherie potentiels. Les examinateurs peuvent également revoir les notifications  lorsqu'un comportement suspect est détecté, ce qui leur permet de prendre des mesures pour prévenir la fraude.

L'application EXAM'IN utilise des techniques de surveillance sophistiquées pour détecter les cas de tricherie potentiels. Il peut détecter les comportements suspects tels que le mouvement de la tête, détections d'autres objets comme des personnes, téléphone portable etc.

En fin de compte, EXAM'IN est une application de surveillance d'examen en ligne de premier ordre qui offre une surveillance en temps réel pour détecter les cas de triche potentiels. Les examinateurs peuvent ainsi avoir l'assurance que les résultats de leurs examens reflètent les connaissances et les compétences des candidats, et les candidats peuvent avoir la certitude que l'examen est équitable et transparent.

## Video 

- Youtube 
https://youtu.be/M56X_fXVp8M

## Fonctionnalités majeures

- Gestion de 2 types utilisateurs (Candidat et Organisateur)

- Gestion d'un examen (Ajout, Suppression, Ajout d'un candidat, suivi, publication, ...)

- Surveiller un examen avec la connexion de 2 smartphones en utilisant des QR code

- ...

## Details sur les dossiers

- **CAPTURE WEB** : l'ensemble des captures de l'application Web (Django)

- **CAPTURE APP** : l'ensemble des captures de l'application Mobile (React Native)

- **DOCS** : le cahier des charges et la presentation

- **DATA** : des fichiers de données utilisés

- **examinapp** : le code source de l'application mobile React Native

- **examinweb** : le code source de l'application web Django

## Comment lancer l'application web django ?

- Créer un environnement virtuel et l'activer

- Utiliser le fichier requirements.txt dans le dossier examinweb pour installer l'ensemble des dependances (**pip install -r requirements.txt**) NB: faut se mettre dans le dossier examinweb

- Créer un compte super-administrateur pour accéder à la page admin (**python manage.py createsuperuser**) NB: faut se mettre dans le dossier examinweb

- Démarrer l'application (**python manage.py runserver**) NB: faut se mettre dans le dossier examinweb

Pour pouvoir communiquer avec l'application mobile, faudra démarrer l'application avec votre adresse IP utilisé et le port 8000 comme suit (**python manage.py runserver 192.X.X.X:8000**) avant veuillez ajouter votre adresse dans ALLOW_HOSTS dans le  fichier Settings.py 

## Comment lancer l'application mobile React Native ?

- Vous aurez besoin de télécharger l'application mobile (**Expo Go**) sur votre smartphone 

- Installer Expo sur votre machine avec npm ou yarn (Voir la partie documentation React Native avec Expo)

- Faites (**npm install**) pour installer toutes les dependances

- Démarrer le projet avec (**expo start**)

- Scannez le QR code sur la console et utilisez votre téléphone comme émulateur

A noter qu'il faudra modifier dans quelques fichiers la variable constante SERVER_URL


## Contactez-nous en cas de besoin

- Khadim DIAKHATE : dkhadim2412@gmail.com
- Papa Madaour Seck : papamadaour.seck@edu.univ-paris13.fr 