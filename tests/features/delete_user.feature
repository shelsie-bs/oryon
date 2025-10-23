Feature: Gestion des comptes
En tant qu’administrateur, je veux gérer les utilisateurs afin de désactiver ou supprimer des comptes problématiques.
  
  Scenario: suppression d'un compte
    Given le mock server Oryon est en ligne
    And l'utilisateur avec l'id 2 existe
    When Je supprime le compte de l'utilisateur 2
    Then le code de la réponse doit être 200
    And la réponse doit inclure le message "Utilisateur supprimé avec succès"