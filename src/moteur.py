# Moteur de decision de contact client : regles v0.1 (voir docs/06_regles_gherkin.feature)
# Ordre d'application : R01 age, R02 risque, R03 KYC, R04 consentement, R05 plafond, R06 envoi.

PLAFOND_CONTACTS = 3  # hypothese H2 : bloque a partir de 3 (question 27 a confirmer avec le metier)
ORDRE_CANAUX = [("optin_push", "PUSH"), ("optin_email", "EMAIL"), ("optin_sms", "SMS")]


def _vide(v):
    return v is None or v != v  # None ou NaN


def decider(client, temps_reel=None):
    """Retourne la decision, le canal, tous les motifs rencontres et les traces."""
    c = dict(client)
    if temps_reel:
        c.update(temps_reel)  # la valeur temps reel prime sur le batch J-1 (S13)

    motifs, traces = [], []

    # R01 : age (une ligne sans age est rejetee, cf. data contract)
    age = c.get("age")
    if _vide(age):
        motifs.append("REJECTED_DATA")
        traces.append("age : valeur vide, ligne rejetee (data contract)")
    elif age < 18:
        motifs.append("EXCLUDED_MINOR")

    # R02 : risque (vide = vrai, par prudence)
    d = c.get("default_credit")
    if _vide(d):
        motifs.append("EXCLUDED_RISK")
        traces.append("default_credit : valeur vide traitee comme vrai")
    elif bool(d):
        motifs.append("EXCLUDED_RISK")

    # R03 : KYC (tout ce qui n'est pas VALID bloque, vide inclus)
    kyc = c.get("kyc_status")
    if kyc != "VALID":
        motifs.append("EXCLUDED_KYC")
        if _vide(kyc):
            traces.append("kyc_status : valeur vide traitee comme EXPIRED")

    # R04 : consentement (vide = refus, RGPD)
    canaux = []
    for champ, nom in ORDRE_CANAUX:
        v = c.get(champ)
        if _vide(v):
            traces.append(champ + " : valeur vide traitee comme refus (RGPD)")
        elif bool(v):
            canaux.append(nom)
    if not canaux:
        motifs.append("EXCLUDED_OPT_OUT")

    # R05 : plafond de contacts (vide = plafond atteint)
    camp = c.get("campaign")
    if _vide(camp):
        motifs.append("EXCLUDED_CAP")
        traces.append("campaign : valeur vide traitee comme plafond atteint")
    elif camp >= PLAFOND_CONTACTS:
        motifs.append("EXCLUDED_CAP")

    # R06 : decision finale
    if motifs:
        return {"decision": motifs[0], "canal": None, "motifs": motifs, "traces": traces}
    return {"decision": "SEND", "canal": canaux[0], "motifs": [], "traces": traces}
