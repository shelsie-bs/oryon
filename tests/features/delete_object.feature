Feature: Gestion des objets (admin)
  En tant qu’administrateur,
  Je veux supprimer un objet inapproprié
  Afin de garder la plateforme saine.

  Scenario: Suppression réussie d’un objet inapproprié
    Given le mock server Oryon est en ligne
    When je supprime l’objet avec l’identifiant 6
    Then la réponse doit confirmer la suppression avec le code 200
