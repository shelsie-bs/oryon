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
- Étudiant: Stella
    
    (image_Miro)

- Admin: Shyn
 
    (image_Miro)
    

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
    - Peut mettre à jour ses informations personnelles (nom, email, mot de passe)  
    - Peut supprimer son propre compte  

  - **Objets :**  
    - Peut publier un objet (livre, calculatrice, fourniture, etc.)  
    - Peut ajouter une description, une catégorie, une localisation, une photo (si option activée)  
    - Peut modifier uniquement ses propres objets  
    - Peut supprimer uniquement ses propres objets  
    - Peut marquer un objet comme indisponible  

  - **Recherche & navigation :**  
    - Peut rechercher et consulter la liste des objets disponibles  
    - Peut utiliser les filtres (par type, catégorie, localisation, disponibilité)  
    - Peut consulter la fiche détaillée d’un objet  

  - **Transactions :**  
    - Peut réserver un objet publié par un autre étudiant  
    - Peut annuler ses propres réservations  
    - Peut consulter l’historique de ses réservations / achats  
    - Peut consulter l’historique de ses objets publiés  

  - **Support & réclamations :**  
    - Peut signaler un problème lié à un objet ou une transaction  
    - Peut déposer une réclamation (objet non reçu, utilisateur inactif, litige, etc.)  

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

