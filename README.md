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

- Étudiant: 
   - connexion/inscription obligatoire pour l'utilisation
   -   
- Admin: Tous les droits, s'occupe de la gestion des utilisateurs, peut décider des supprimer des objets mis en ligne par les étudiants, peut consulter les transactions

s