Feature: Gestion des comptes
En tant qu’administrateur, je veux gérer les utilisateurs afin de désactiver ou supprimer des comptes problématiques.

  Scenario: désactivation d'un compte
    Given le mock server Oryon est en ligne
    And l'utilisateur avec l'id 1 existe
    When Je modifie le statut du compte de l'utilisateur 1
    Then le code de la réponse doit être 200
    And la réponse doit inclure l'utilisateur 1 avec son statut modifié
