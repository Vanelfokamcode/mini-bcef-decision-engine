# Moteur de decision de contact client : regles metier v0.1
# Statut : hypotheses a valider avec le metier.
#
# Ordre d'application (le premier motif rencontre est le motif retenu) :
#   R01 EXCLUDED_MINOR   age < 18
#   R02 EXCLUDED_RISK    default_credit vrai ou vide
#   R03 EXCLUDED_KYC     kyc_status different de VALID (vide inclus)
#   R04 EXCLUDED_OPT_OUT aucun canal avec consentement (vide = non)
#   R05 EXCLUDED_CAP     campaign >= 3 (hypothese H2, a confirmer)
#   R06 SEND             canal choisi dans l'ordre push, email, sms

Feature: Decision de contact d'un client

  Scenario: S1 client eligible avec consentement push
    Given un client majeur, sans defaut, KYC VALID, campaign = 1
    And optin_push = vrai
    When le moteur evalue la demande de contact
    Then la decision est SEND
    And le canal retenu est PUSH

  Scenario: S2 client eligible avec seulement le consentement email
    Given un client majeur, sans defaut, KYC VALID, campaign = 1
    And optin_push = faux et optin_email = vrai et optin_sms = faux
    When le moteur evalue la demande de contact
    Then la decision est SEND
    And le canal retenu est EMAIL

  Scenario: S3 client mineur
    Given un client de 17 ans, par ailleurs eligible
    When le moteur evalue la demande de contact
    Then la decision est EXCLUDED_MINOR

  Scenario: S4 client en defaut malgre un profil parfait
    Given un client majeur avec default_credit = vrai, KYC VALID et tous les consentements
    When le moteur evalue la demande de contact
    Then la decision est EXCLUDED_RISK

  Scenario: S5 information de defaut manquante
    Given un client majeur avec default_credit vide, par ailleurs eligible
    When le moteur evalue la demande de contact
    Then la decision est EXCLUDED_RISK
    And la trace indique "valeur vide traitee comme vrai"

  Scenario: S6 KYC expire
    Given un client majeur, sans defaut, avec kyc_status = EXPIRED
    When le moteur evalue la demande de contact
    Then la decision est EXCLUDED_KYC

  Scenario: S7 KYC vide
    Given un client majeur, sans defaut, avec kyc_status vide
    When le moteur evalue la demande de contact
    Then la decision est EXCLUDED_KYC

  Scenario: S8 aucun consentement
    Given un client majeur, sans defaut, KYC VALID, avec optin_email, optin_push et optin_sms = faux
    When le moteur evalue la demande de contact
    Then la decision est EXCLUDED_OPT_OUT

  Scenario: S9 consentements non renseignes
    Given un client majeur, sans defaut, KYC VALID, avec optin_email, optin_push et optin_sms vides
    When le moteur evalue la demande de contact
    Then la decision est EXCLUDED_OPT_OUT
    And la trace indique "valeur vide traitee comme refus (RGPD)"

  Scenario: S10 plafond depasse
    Given un client eligible avec campaign = 3
    When le moteur evalue la demande de contact
    Then la decision est EXCLUDED_CAP

  Scenario: S11 limite du plafond (a confirmer avec le metier)
    Given un client eligible avec campaign = 2
    When le moteur evalue la demande de contact
    Then la decision est SEND
    And la question de la limite (2 ou 3) est consignee dans les questions ouvertes

  Scenario: S12 plusieurs motifs en meme temps
    Given un client de 17 ans avec kyc_status = EXPIRED et campaign = 5
    When le moteur evalue la demande de contact
    Then la decision retenue est EXCLUDED_MINOR
    And la trace conserve aussi EXCLUDED_KYC et EXCLUDED_CAP

  Scenario: S13 consentement retire entre le batch J-1 et la decision
    Given un client eligible dont optin_email = vrai dans le batch J-1
    And le client retire son consentement email avant la decision, et n'a aucun autre consentement
    When le moteur evalue la demande de contact
    Then la decision est EXCLUDED_OPT_OUT
    And la valeur temps reel prime sur la valeur du batch
