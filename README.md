# 🚀 API Oryon – Documentation

![Version](https://img.shields.io/badge/Version-1.0-blue?style=for-the-badge)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-green?style=for-the-badge&logo=fastapi)

---

# 📑 Table des matières
- [Sprint 1 – Problématique & Analyse](#sprint-1--api-oryon)
- [Acteurs](#acteurs)
- [Personnas](#personnas)
- [Cas d'utilisation](#cas-dutilisation)
- [Authentification et droits](#authentification-et-droits)
- [Diagrammes](#diagrammes)
- [Requêtes Postman](#requêtes-postman)
- [Sprint 2 – Modèle relationnel](#sprint-2--api-oryon)
- [Critères d’acceptation](#critères-dacceptation-des-récits-utilisateurs)
- [Sprint 3 – Modèle & Composants](#sprint-3--api-oryon)
- [Sprint 4 – Authentification](#sprint-4--api-oryon)
- [Déploiement et utilisation](#deploiement-et-utilisation---api-oryon)

---

# Description du projet – Oryon

Oryon est une plateforme numérique conçue pour faciliter le prêt, le partage et la gestion de matériel scolaire entre étudiants. L’objectif du projet est de créer un outil simple, efficace et sécurisé permettant aux membres du collège de mettre à disposition les objets qu’ils n’utilisent plus et d’emprunter ceux dont ils ont besoin temporairement.

L’application offre plusieurs fonctionnalités essentielles :

- Publication d’articles : un étudiant peut ajouter un item (livre, calculatrice, équipement, etc.) avec description, photo et disponibilité.

- Réservation : les utilisateurs peuvent consulter les items disponibles et en faire la réservation.

- Gestion des prêts : l’application enregistre les échanges, les dates de début et de fin, et assure le suivi des emprunts.

- Authentification sécurisée : accès par compte utilisateur, avec gestion des droits et protection des données.

- Historique et état du matériel : chaque article possède une fiche détaillée pour faciliter la transparence et la confiance entre les étudiants.

Grâce à Oryon, le collège encourage une utilisation plus responsable et collaborative des ressources. Le projet vise à réduire les coûts d’achat de matériel, diminuer le gaspillage et renforcer l’entraide au sein de la communauté étudiante.

# Sprint 1 \- API "Oryon"

## Description de la problématique

- Constat : beaucoup d’étudiants ont du matériel (livres, calculatrices, équipements) qu’ils n’utilisent plus, alors que d’autres en ont besoin temporairement.  
    
- Problème : absence d’un système simple de prêt/partage au sein du collège → gaspillage, achats inutiles.  
    
- Solution : créer une application de partage où les étudiants publient, réservent et échangent du matériel scolaire.

## Acteur

- Étudiant  
    
  - publie des objets  
  - recherche, reserve, achète des objets  
  - gère ses publications/ses réservations


- Admin  
    
  - Supervise la plateforme  
  - supprime des objets inappropriés  
  - gère les utilisateurs  
    
## Personnas

![Personna miro](images/miro/Oryon_Persona.jpg)
    
## Cas d'utilisation

1. Publier un objet (étudiant)  
     
   En tant qu'étudiant, je veux publier des objets que je n'utilise plus, afin de le rendre disponible pour les autres.  
     
2. Réserver un objet (étudiant)  
     
   En tant qu'étudiant, je veux réserver un objet, afin de l'utiliser pendant une période donnée  
     
3. Acheter un objet (étudiant)  
     
   En tant qu'étudiant, je veux acheter un objet, afin de l'obtenir définitivement et ne plus dépendre d’un prêt  
     
4. Gestion des objets (admin)  
     
   En tant qu'admin, je veux supprimer du contenu inapproprié, afin de garder la plateforme saine  

5. Rechercher un objet (étudiant) 

   En tant qu’étudiant, je veux filtrer les objects par type ou localisation, afin de trouver rapidement ce que je cherche

6. Superviser les utilisateurs (admin)

   En tant qu’admin, je veux gérer les utilisateurs, afin de supprimer ou de désactiver  les comptes problématiques

## Authentification et droits

- **Étudiant**  

  - **Authentification :**  
    - Connexion / inscription obligatoire pour accéder à l’application  
    - Mettre à jour ses informations personnelles (nom, email, mot de passe)  
    - Supprimer son propre compte  

  - **Objets :**  
    - Publier un objet (livre, calculatrice, fourniture, etc.)  
    - Ajouter une description, une catégorie, une localisation, une photo (si option activée)  
    - Modifier uniquement ses propres objets  
    - Supprimer uniquement ses propres objets  
    - Marquer un objet comme indisponible  

  - **Recherche & navigation :**  
    - Rechercher et consulter la liste des objets disponibles  
    - Utiliser les filtres (par type, catégorie, localisation, disponibilité)  
    - Consulter la fiche détaillée d’un objet  

  - **Transactions :**  
    - Réserver un objet publié par un autre étudiant  
    - Annuler ses propres réservations  
    - Consulter l’historique de ses réservations / achats  
    - Consulter l’historique de ses objets publiés  

  - **Support & réclamations :**  
    - Signaler un problème lié à un objet ou une transaction  
    - Déposer une réclamation (objet non reçu, utilisateur inactif, litige, etc.)  

- **Admin**  

  - **Authentification :**  
    - Tous les droits de l’étudiant  
    - Ne peut pas être supprimé par un étudiant  

  - **Gestion des utilisateurs :**  
    - Consulter la liste complète des utilisateurs  
    - Supprimer ou désactiver un compte  
    - Réactiver un utilisateur bloqué  
    - Modifier certains attributs de compte (rôle, statut actif)  

  - **Gestion des objets :**  
    - Tous les droits de l’étudiant  
    - Supprimer n’importe quel objet mis en ligne (inapproprié, faux, non conforme)  
    
  - **Supervision des transactions :**  
    - Consulter toutes les réservations et achats  
    - Annuler une réservation  
    - Forcer une confirmation ou un refus en cas de litige  
    - Consulter l’historique global des transactions  

  - **Support & assistance :**  
    - Traiter les réclamations déposées par les étudiants  
    - Contacter les utilisateurs pour résoudre un litige  
    - Sanctionner un utilisateur (suspension, bannissement) 

  - **Supervision globale :**  
    - Consulter les statistiques (nombre d’objets publiés, transactions, utilisateurs actifs)  
    - Garantir la sécurité et le bon fonctionnement de la plateforme  

## Diagrammes
### Diagramme de classe
![Diagramme de classe](images/diagrammes/classe/Diagramme_Classe/Diagramme_Classe.png)

### Diagramme de cas d'utilisation(étudiant)
![Diagramme de cas d’utilisation](images/diagrammes/cas_utilisation/etudiant.png)

### Diagramme de cas d'utilisation(admin)
![Diagramme de cas d’utilisation](images/diagrammes/cas_utilisation/Admin.png)

---

# Requêtes Postman

Workspace Postman : 
- Lien https://shelsiebenj-4110785.postman.co/workspace/Oryon_API~702796f3-80c2-4f7b-8a34-80221e8db3a3/collection/48024470-a96663fd-f985-4a4d-8cea-790bb7112161?action=share&source=copy-link&creator=48024470

---


# Sprint 2 \- API "Oryon"

## Diagramme de modèle relationnel (entité-relation)
- https://git.dti.crosemont.quebec/shyn/oryon/-/blob/BD/diagrammes/mod%C3%A8leRelationnel.puml?ref_type=heads

### Diagramme entité-relation
![Diagramme entité-relation](images/diagrammes/diagramme_entité-relation.png)

---


## Critères d’acceptation des récits utilisateurs

| # | Récits utilisateurs | Critères d’acceptation |
|---|-------------|------------------------|
| 1 | **Publier un objet (étudiant)** | - L’étudiant doit être connecté.<br>- Le titre, la description et la catégorie sont obligatoires.<br>- Une confirmation (code 200) est renvoyée avec l’objet créé.<br>- L’objet devient visible dans la liste publique. |
| 2 | **Réserver un objet (étudiant)** | - L’étudiant doit être connecté et l’objet doit être disponible.<br>- Une transaction est créée avec un statut `EN_ATTENTE`.<br>- Une réponse 200 confirme la réservation.<br>- L’objet devient temporairement indisponible pour d’autres. |
| 3 | **Acheter un objet (étudiant)** | - L’étudiant doit être connecté.<br>- L’objet doit être disponible à l’achat.<br>- L’achat crée une transaction avec le statut `CONFIRMEE`.<br>- L’objet passe en `disponible = FALSE`.<br>- Une réponse 200 confirme l’achat. |
| 4 | **Rechercher un objet (étudiant)** | - L’utilisateur peut filtrer par type, catégorie ou localisation.<br>- La recherche retourne uniquement les objets disponibles.<br>- Si aucun résultat n’est trouvé, un message “Aucun objet disponible” s’affiche. |
| 5 | **Gestion des objets (admin)** | - L’administrateur peut consulter la liste des objets.<br>- Il peut supprimer tout contenu jugé inapproprié.<br>- Une suppression valide renvoie un code 200 et un message de confirmation.<br>- L’objet disparaît immédiatement de la liste. |
| 6 | **Superviser les utilisateurs (admin)** | - L’administrateur peut consulter la liste complète des utilisateurs.<br>- Il peut désactiver, supprimer ou réactiver un compte.<br>- Les actions sont enregistrées et visibles dans l’interface admin.<br>- Une action invalide (ex : suppression de soi-même) renvoie une erreur 404. |


---


# Sprint 3 \- API "Oryon"

### Diagramme de classes du modèle (base de données)
Ce diagramme illustre les entités principales persistées dans la base de données Oryon.

![Diagramme de classes du modèle](images/diagrammes/diagramme_classe_modele.png)

![Diagramme des composants](images/diagrammes/composants.png)
> - Un **Utilisateur** vend plusieurs **Articles**.  
> - Un **Article** peut être **réservé** ou **vendu**. 
> - Une **Vente** lie un **acheteur**, un **vendeur** et un **Article**. s 
> - Une **Réservation** précède généralement une **Vente**. 

---


# Sprint 4 – API "Oryon"

# Authentification (JWT + rôles + sécurité)

Objectif : implémenter un système d’authentification sécurisé permettant de :

- Se connecter  
- Recevoir un token JWT  
- Accéder à des routes protégées  
- Différencier les rôles **admin** et **étudiant**

---

## 1. Hash du mot de passe (bcrypt)

- Hash automatique avant l’enregistrement  
- Vérification lors du login

Exemple :
python
hashed_pw = bcrypt.hash(password)
bcrypt.verify(password, hashed_pw)

# Deploiement et utilisation - API "Oryon"

Cette section explique comment exécuter l’API Oryon en local, comment lancer les tests et comment déployer le projet sur le serveur **Idefix**.

---

## 1. Prérequis

Avant d'utiliser ou déployer l'API, assurez-vous d’avoir :

- **Docker Desktop** (obligatoire)
- **Docker Compose**
- **Python 3.12+** (optionnel si tests en local)
- Accès SSH au serveur **Idefix** pour le déploiement

---

## 2. Lancer l’API en local (Docker)

Depuis la racine du projet :

bash
docker-compose up --build


## 3. Accéder à l’API déployée
🔗 Base URL :

http://idefix.dti.crosemont.quebec:10165/

🔗 Swagger UI :

http://idefix.dti.crosemont.quebec:10165/docs

🔗 Redoc :

http://idefix.dti.crosemont.quebec:10165/redoc