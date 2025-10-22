Feature: Publier un objet
  En tant qu'étudiant,
  Je veux publier un objet que je n'utilise plus
  Afin de le rendre disponible pour les autres.

  Scenario: Création d’un nouvel objet via l’API Mock
    Given le mock server Oryon est en ligne
    When je crée un nouvel objet avec le titre "Ordinateur portable Dell Inspiron 15"
    Then la réponse doit contenir l'objet créé avec un id
