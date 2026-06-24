# Patterns Valides — CDM Cartons / Corners / Timing des buts

> Source : StatsBomb Open Data (WC 2018 & 2022)
> Discovery : 2018 (64 matchs) | Validation : 2022 (64 matchs)
> Correction multi-tests : Benjamini-Hochberg FDR α=0.05
> Seuil OOS : même direction d'effet + p_val ≤ 0.10
> Marge bookmaker estimée : 6%

---

## Statistiques de base (128 matchs)

| Métrique | Valeur |
|----------|--------|
| Buts/match | 2.95 |
| Buts 1ère mi-temps/match | 0.91 |
| Buts 2e mi-temps/match | 2.05 |
| Cartons jaunes/match | 3.35 |
| Cartons rouges/match | 0.02 |
| Cartons totaux/match | 3.38 |
| Cartons après 70'/match | 1.38 |
| Corners/match | 8.97 |
| % matchs avec but >75' | 49.2% |
| % matchs à élimination directe | 25.0% |
| Fautes/match | 28.52 |
| % matchs BTTS | 47.7% |

---

## Limites des données

**Corners — lien avec le favori :** StatsBomb Open Data ne fournit pas les cotes pré-match ni les classements FIFA au niveau match. L'hypothèse 'favori → plus de corners' n'a donc pas pu être testée directement. Elle nécessiterait une jointure avec une source externe (ex. classement FIFA à la date du match ou odds historiques).

---

## Résultat global : 0 pattern actionnable

3 pattern(s) ont survécu aux tests statistiques (BH FDR + OOS).
Aucun ne constitue un edge exploitable après analyse du marché correspondant.
Voir les détails ci-dessous.

---

## Pattern 1 (H14) : 2e mi-temps: plus de buts que 1ère (déjà pricé ?)

| Paramètre | Discovery 2018 | Validation 2022 |
|-----------|---------------|-----------------|
| n (dans condition) | 64 | 64 |
| Moyenne base | 0.859 | 0.953 |
| Moyenne condition | 2.000 | 2.094 |
| Effet Δ | 1.1406 | 1.1406 |
| p brut | 0.000 | 0.000 |
| p BH | 0.000 | 0.001 |
| OOS | — | ✅ Confirmé |


**Verdict actionnable : **NON** — effet connu, universellement intégré dans les cotes**

> L'augmentation de buts en 2e mi-temps est l'un des faits les plus documentés du football. Tout opérateur sérieux le price déjà correctement dans ses marchés mi-temps et nombre de buts par mi-temps.

---

## Pattern 2 (H16) : Buts 76-90 min : fréquence vs uniforme (1/6)

| Paramètre | Discovery 2018 | Validation 2022 |
|-----------|---------------|-----------------|
| n (dans condition) | 183 | 195 |
| Taux de base | 0.167 | 0.167 |
| Taux conditionnel | 0.344 | 0.364 |
| Effet Δ | 0.1776 | 0.1974 |
| p brut | 0.000 | 0.000 |
| p BH | 0.000 | 0.000 |
| OOS | — | ✅ Confirmé |

**Cote juste (si bookie = taux de base) :** 6.00  
**Cote bookie après marge 6% :** 5.64  
**EV estimé :** 0.9416 _(EV calculé en supposant que le bookie price à 1/6 — hypothèse irréaliste)_  

**Verdict actionnable : **NON** — bookmakers utilisent les vrais taux historiques (~35%), pas 1/6**

> Le taux de 35% de buts dans les 15 dernières minutes est un fait connu. Les opérateurs pricent les marchés 'but après 75'' avec ce taux réel (~2.0–2.5x), pas avec des cotes basées sur 1/6 (5.6x). L'edge théorique disparaît dès que le bookmaker utilise les vraies données historiques.

---

## Pattern 3 (H19) : Match >2.5 buts → P(but 85-90') plus élevée

| Paramètre | Discovery 2018 | Validation 2022 |
|-----------|---------------|-----------------|
| n (dans condition) | 28 | 31 |
| Taux de base | 0.422 | 0.328 |
| Taux conditionnel | 0.714 | 0.484 |
| Effet Δ | 0.2924 | 0.1557 |
| p brut | 0.002 | 0.083 |
| p BH | 0.008 | 0.250 |
| OOS | — | ⚠️ Tendance (non BH) |

**Cote juste (si bookie = taux de base) :** 2.37  
**Cote bookie après marge 6% :** 2.23  
**EV estimé :** 0.5915 _(EV calculé vs taux de base général — ne tient pas compte des ajustements live)_  

> ⚠️ **Signal faible** — n_disc=28 < 30  

**Verdict actionnable : **NON** — condition observable uniquement en live (bookie ajuste en temps réel)**

> La condition '>2.5 buts dans le match' n'est pas connue pré-match. En live, quand un match atteint 3 buts, les cotes pour 'prochain but' sont déjà dramatiquement ajustées par l'opérateur. De plus : effect réduit de 30pp (discovery) à 16pp (validation), signal fragile (n=27).

---
