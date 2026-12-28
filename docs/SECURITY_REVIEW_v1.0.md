# 🔒 Revue de sécurité — v1.0

| Champ | Valeur |
|---|---|
| Version | v1.0.0 |
| Relecteur | [NOM] |
| Date | AAAA-MM-JJ |
| Verdict | ☐ Approuvé  ☐ Approuvé avec réserves  ☐ Refusé |

Référence : [THREAT_MODEL.md](../threat-model/THREAT_MODEL.md)

## 1. Code

- [ ] Aucune dépendance d'exécution non justifiée
- [ ] Aucun `eval`, `exec`, `pickle`, `shell=True`
- [ ] Entrées (JSON) validées et rejetées si inconnues
- [ ] Erreurs gérées sans fuite d'informations sensibles
- [ ] Journaux : secrets masqués (test `test_redaction`)

## 2. Secrets et données

- [ ] Aucun secret, clé ou jeton dans le dépôt et l'historique (scan de secrets)
- [ ] `.gitignore` couvre `.env`, `*.key`, `*.pem`, `secrets/`
- [ ] Aucun contenu classifié ou à distribution contrôlée
- [ ] Aucune donnée personnelle non autorisée

## 3. Chaîne d'approvisionnement

- [ ] `pip-audit` sans faille connue
- [ ] THIRD_PARTY_NOTICES.md à jour
- [ ] Compatibilité des licences vérifiée
- [ ] Actions CI épinglées et permissions minimales

## 4. Dépôt et gouvernance

- [ ] Protection de la branche `main` (revue obligatoire, CI verte)
- [ ] CODEOWNERS actif
- [ ] Signalement privé de vulnérabilités activé
- [ ] Commits signés ou `Signed-off-by`
- [ ] SECURITY.md, CLA.md, LICENSE présents

## 5. Conformité radio

- [ ] Aucun mode d'émission réelle
- [ ] Rappel ANFR/ARCEP présent dans la documentation

## 6. Constats

| ID | Gravité | Description | Action | Statut |
|---|---|---|---|---|
| F-01 | 🔴/🟠/🟡/🟢 | | | Ouvert |

Constat connu : T8 (taille maximale du fichier de configuration), à traiter en v1.1.

## 7. Décision

- [ ] Aucune faille critique ou haute ouverte
- [ ] Verdict signé, tag `v1.0.0` autorisé

Signature : ____________________   Date : ____________
