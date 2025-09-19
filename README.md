# Gestion de Réservation d'Hôtel

## Objectif
Ce projet vise à créer une application web de gestion de réservation d'hôtel, permettant aux utilisateurs de vérifier la disponibilité des chambres, de faire des réservations et de gérer leurs séjours. L'application est testée à l'aide de Selenium et unittest pour garantir sa qualité et sa fiabilité.

## Fonctionnalités de l'Application
L'application comprend les fonctionnalités suivantes :
- **Page de connexion** : Authentification des utilisateurs.
- **Tableau de bord** : Vue d'ensemble des réservations et de la disponibilité des chambres.
- **Formulaire de réservation** : Soumission d'une demande de réservation avec les détails de l'utilisateur et des dates.

## Stratégie de Test
Les tests ont été priorisés en fonction des fonctionnalités critiques de l'application. Les cas suivants ont été couverts :
- **Tests de navigation** : Vérification des redirections des liens et menus.
- **Tests de formulaires** : Validation des soumissions avec des données valides et invalides.
- **Tests de données** : Assurance que les réservations sont correctement enregistrées et affichées.
- **Tests d’interface** : Vérification de la présence d'éléments essentiels, comme les boutons de soumission.

## Bugs Découverts
- **Bug 1** : Impossible de réserver une chambre si la date de début est égale à la date de fin.
  - **Étapes pour reproduire** : Sélectionner la même date pour le début et la fin, puis soumettre le formulaire.
  - **Capture d'écran** : ![Screenshot](URL_DE_CAPTURE)

- **Bug 2** : Message d'erreur non affiché lors d'une soumission de formulaire vide.
  - **Étapes pour reproduire** : Soumettre le formulaire sans remplir les champs requis.
  - **Capture d'écran** : ![Screenshot](URL_DE_CAPTURE)

## Exécution des Tests
Pour exécuter la suite de tests, veuillez suivre les étapes ci-dessous :

### Prérequis
- Python 3.x
- Selenium

