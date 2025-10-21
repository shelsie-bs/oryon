Feature: Acheter un objet
  En tant qu'étudiant,
  Je veux acheter un objet
  Afin de le posséder définitivement.

  Scenario: Achat réussi d’un objet disponible
    Given le mock server Oryon est en ligne
    When j’achète l’objet avec l’identifiant 6
    Then la réponse doit confirmer la transaction avec le status "PAYEE"
