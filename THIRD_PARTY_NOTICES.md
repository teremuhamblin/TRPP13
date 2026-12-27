# 📦 THIRD PARTY NOTICES — TRPP13

Ce fichier liste les composants tiers utilisés, référencés ou prévus par TRPP13. Ces composants restent soumis à **leurs propres licences**, qui prévalent pour eux (voir article 6 de la [LICENSE](LICENSE)). Les licences ci-dessous sont indicatives : **vérifiez la licence exacte de la version que vous intégrez** avant toute distribution.

## 🧱 Composants

| Composant | Usage dans TRPP13 | Licence indicative | Site officiel | Intégration |
|---|---|---|---|---|
| GNU Radio | Radio logicielle, flowgraphs | GPL-3.0-or-later | https://www.gnuradio.org | Dépendance externe |
| Codec2 | Voix bas débit | LGPL-2.1 | https://github.com/drowe67/codec2 | Dépendance externe |
| M17 / gr-m17 | Protocole radio numérique ouvert | Voir dépôt amont | https://m17project.org | Dépendance externe |
| Meshtastic | Maillage LoRa | Voir dépôt amont (firmware : GPL-3.0) | https://meshtastic.org | Interopérabilité |
| libsodium | Cryptographie moderne | ISC | https://libsodium.org | Dépendance externe |
| OpenSSL | TLS / PKI | Apache-2.0 (3.x) | https://www.openssl.org | Dépendance externe |

## 📚 Standards et références (non redistribués)

| Référence | Éditeur | Statut |
|---|---|---|
| NISP / ADatP-34 | OTAN | Catalogue public, consulté en lecture seule |
| STANAG 5066 (AComP-5066) | OTAN | Métadonnées publiques uniquement |
| STANAG 5516 (ATDLP-5.16, Link 16) | OTAN | Distribution contrôlée : **aucun contenu reproduit** |

## ⚖️ Règles de conformité

1. Les composants tiers ne sont **pas** relicenciés sous la licence ARMÉE.
2. Toute redistribution (binaire ou source) doit joindre les textes de licence et mentions de copyright requis.
3. Les composants GPL/LGPL imposent des obligations (accès au code source, liens dynamiques, etc.) à examiner avant diffusion.
4. Le code TRPP13 combiné à un composant copyleft peut être soumis à ce copyleft : analyse juridique requise avant diffusion.
5. Les textes complets des licences sont placés dans `LICENSES/` (un fichier par licence, nommage SPDX).
6. Mettre à jour ce fichier à chaque ajout, retrait ou changement de version d'une dépendance.

## 📝 Modèle d'entrée

```text
Nom        :
Version    :
Licence    : (identifiant SPDX)
Copyright  :
Source     :
Modifié    : oui / non
```
