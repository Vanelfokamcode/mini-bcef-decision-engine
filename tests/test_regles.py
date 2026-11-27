from moteur import decider


def base(**kw):
    """Un client eligible : on change seulement ce que le scenario veut tester."""
    c = {"client_id": "CLI_TEST", "age": 35, "default_credit": False, "kyc_status": "VALID",
         "campaign": 1, "optin_push": True, "optin_email": False, "optin_sms": False}
    c.update(kw)
    return c


def test_s1_eligible_push():
    r = decider(base())
    assert r["decision"] == "SEND" and r["canal"] == "PUSH"


def test_s2_eligible_email_seulement():
    r = decider(base(optin_push=False, optin_email=True))
    assert r["decision"] == "SEND" and r["canal"] == "EMAIL"


def test_s3_mineur():
    assert decider(base(age=17))["decision"] == "EXCLUDED_MINOR"


def test_s4_defaut_malgre_profil_parfait():
    r = decider(base(default_credit=True, optin_email=True, optin_sms=True))
    assert r["decision"] == "EXCLUDED_RISK"


def test_s5_defaut_vide():
    r = decider(base(default_credit=None))
    assert r["decision"] == "EXCLUDED_RISK"
    assert "valeur vide traitee comme vrai" in " ".join(r["traces"])


def test_s6_kyc_expire():
    assert decider(base(kyc_status="EXPIRED"))["decision"] == "EXCLUDED_KYC"


def test_s7_kyc_vide():
    assert decider(base(kyc_status=None))["decision"] == "EXCLUDED_KYC"


def test_s8_aucun_consentement():
    r = decider(base(optin_push=False, optin_email=False, optin_sms=False))
    assert r["decision"] == "EXCLUDED_OPT_OUT"


def test_s9_consentements_vides():
    r = decider(base(optin_push=None, optin_email=None, optin_sms=None))
    assert r["decision"] == "EXCLUDED_OPT_OUT"
    assert "valeur vide traitee comme refus (RGPD)" in " ".join(r["traces"])


def test_s10_plafond_depasse():
    assert decider(base(campaign=3))["decision"] == "EXCLUDED_CAP"


def test_s11_limite_du_plafond():
    assert decider(base(campaign=2))["decision"] == "SEND"


def test_s12_plusieurs_motifs():
    r = decider(base(age=17, kyc_status="EXPIRED", campaign=5))
    assert r["decision"] == "EXCLUDED_MINOR"
    assert r["motifs"] == ["EXCLUDED_MINOR", "EXCLUDED_KYC", "EXCLUDED_CAP"]


def test_s13_consentement_retire_en_temps_reel():
    client = base(optin_push=False, optin_email=True)
    assert decider(client)["decision"] == "SEND"  # avant le retrait
    r = decider(client, temps_reel={"optin_email": False})
    assert r["decision"] == "EXCLUDED_OPT_OUT"  # apres le retrait, le temps reel prime
