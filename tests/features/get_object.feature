Feature: Réservation d’un objet
  En tant qu’étudiant,
  Je veux pouvoir réserver un objet
  Afin de l’utiliser à une date donnée.

  Scenario: Filtrer les objets par titre
    Given le mock server Oryon est en ligne
    When Je fais une recherche par titre "Livre - Introduction à Java"
    Then la réponse status code doit être 200
    And la réponse doit inclure un objet avec le titre "Livre - Introduction à Java"
  
  Scenario: Filtrer les objets par titre
    Given le mock server Oryon est en ligne
    When Je fais une recherche par titre "Livre - Introduction à Kotlin"
    Then la réponse status code doit être 200
    And la réponse doit inclure un message "Article non trouvé"
