# Odoo 19 Abandoned Cart Recovery — Séquence Email Multi-Touch

> Module Odoo 19 de récupération automatique des paniers abandonnés.
> Séquence 3 emails (1h / 24h / 72h), conforme RGPD, mesurable.

[![Odoo Version](https://img.shields.io/badge/Odoo-19.0-875A7B)](https://www.odoo.com)
[![License: LGPL-3](https://img.shields.io/badge/License-LGPL--3-blue)](https://www.gnu.org/licenses/lgpl-3.0)
[![Maintainer](https://img.shields.io/badge/Maintainer-VotreAgence-green)](https://votreagence.com)

---

## Pourquoi ce module ?

Odoo 19 inclut nativement **un seul email** de panier abandonné.
En e-commerce, une séquence multi-touch récupère **5 à 15% des paniers perdus**
contre 2-3% avec un email unique.

Ce module ajoute :

- ✅ **Séquence 3 touches** automatisée (1h, 24h, 72h)
- ✅ **Arrêt automatique** si la commande est confirmée entre deux envois
- ✅ **Coupon de réduction dynamique** sur le 3ème email (optionnel)
- ✅ **Compteur de relances** visible sur chaque bon de commande
- ✅ **Conformité RGPD** native (filtre opt-out sur `res.partner`)
- ✅ **Dashboard KPIs** : taux de récupération, CA récupéré, taux d'ouverture

---

## Mots-clés

`odoo abandoned cart` · `odoo panier abandonné` · `odoo ecommerce email recovery`
`odoo 19 marketing automation` · `odoo cart recovery module`
`récupération panier abandonné odoo` · `odoo website sale automation`

---

## Installation

### Prérequis

- Odoo 19.0 (Community ou Enterprise)
- Modules requis : `website_sale`, `marketing_automation`, `mass_mailing`
- Serveur SMTP sortant configuré

### Via Git

```bash
cd /path/to/odoo/addons
git clone https://github.com/votreagence/website_cart_recovery.git
```

Puis dans Odoo :
**Paramètres → Activer le mode développeur → Apps → Mettre à jour la liste → Installer `Website Cart Recovery`**

### Via ZIP

Téléchargez la [dernière release](https://github.com/votreagence/website_cart_recovery/releases),
décompressez dans votre dossier `addons`, relancez Odoo et installez le module.

---

## Configuration

### 1. Activer la séquence

**Site Web → Configuration → Récupération de paniers**

| Paramètre | Valeur recommandée |
|---|---|
| Délai Touch 1 | 1 heure |
| Délai Touch 2 | 24 heures |
| Délai Touch 3 | 72 heures |
| Coupon Touch 3 | Optionnel (ex. `-10%`) |

### 2. Personnaliser les templates email

**Paramètres → Technique → Email → Templates**

Recherchez `Cart Recovery T1 / T2 / T3`.
Chaque template inclut des variables dynamiques :

```jinja
{{ object.partner_id.name }}     # Prénom du client
{{ object.order_line }}          # Produits dans le panier
{{ object.amount_total }}        # Total panier
{{ object.get_portal_url() }}    # Lien direct vers le panier
```

### 3. Vérifier le consentement RGPD

Chaque Automated Action filtre automatiquement :
```python
('partner_id.opt_out', '=', False)
```
Aucun email ne part sans consentement marketing actif.

---

## Fonctionnement technique
