Feature: Réservation d'un objet
En tant qu’étudiant, je veux réserver un objet afin de l’utiliser pendant une période donnée.

  Scenario: réservation réussi d'un objet
    Given Je suis connecté
    When Je fais une nouvelle réservation
    Then le code de la réponse doit être 200
    And la réponse doit inclure une nouvelle réservation pour l'utilisateur de l'id 4

  Scenario: réservation non réussi d'un objet
    Given Je ne suis pas connecté
    When Je fais une nouvelle réservation alors que je ne suis pas connecté
    Then la réponse status code doit être 401
    And la réponse doit inclure un message d'erreur "Unauthorized"
  