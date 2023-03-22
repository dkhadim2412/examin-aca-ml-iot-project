# 2023-ml-iot-m2-G4

<img src="https://drive.google.com/uc?export=view&id=10wDrQFzxIA3c_PzS0-cjUwGKSKaHhHt5" width="500px" height="500px" /> 

## Présentation

TO ADD

## Fonctionnalités majeures

- Gestion de 2 types utilisateurs (Candidat et Organisateur)

- Gestion d'un examen (Ajout, Suppression, Ajout d'un candidat, suivi, publication, ...)

- Surveiller un examen avec la connexion de 2 smartphones en utilisant des QR code

- ...

## Details sur les dossiers

- CAPTURE WEB : l'ensemble des captures de l'application Web (Django)

- CAPTURE APP : l'ensemble des captures de l'application Mobile (React Native)

- DOCS : le cahier des charges et la presentation

- DATA : des fichiers de données utilisés

- examinapp : le code source de l'application mobile React Native

- examinweb : le code source de l'application web Django

## Comment lancer l'application web django ?

- Créer un environnement virtuel et l'activer

- Utiliser le fichier requirements.txt dans le dossier examinweb pour installer l'ensemble des dependances (pip install -r requirements.txt) NB: faut se mettre dans le dossier examinweb

- Créer un compte super-administrateur pour accéder à la page admin (python manage.py createsuperuser) NB: faut se mettre dans le dossier examinweb

- Démarrer l'application (python manage.py runserver) NB: faut se mettre dans le dossier examinweb

Pour pouvoir communiquer avec l'application mobile, faudra démarrer l'application avec votre adresse IP utilisé et le port 8000 comme suit (python manage.py runserver 192.X.X.X:8000) avant veuillez ajouter votre adresse dans ALLOW_HOSTS dans le  fichier Settings.py 

## Comment lancer l'application mobile React Native ?

- Vous aurez besoin de télécharger l'application mobile (Expo Go) sur votre smartphone 

- Installer Expo sur votre machine avec npm ou yarn

- Faites (npm install) pour installer toutes les dependances

- Démarrer le projet avec (expo start)

A noter qu'il faudra modifier dans quelques fichiers la variable constante SERVER_URL


## Contactez-nous en cas de besoin

- Khadim DIAKHATE : dkhadim2412@gmail.com
- Papa Madaour Seck : papamadaour.seck@edu.univ-paris13.fr 