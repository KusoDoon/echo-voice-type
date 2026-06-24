# Patterns Rejetés — CDM Cartons / Corners / Timing des buts

> Total hypothèses testées : 54 (27 en discovery + 27 en validation)
> Total candidats rejetés (phase discovery) : 24

| # | ID | Condition | n | p_brut | p_BH | Raison du rejet |
|---|-----|-----------|---|--------|------|-----------------|
| 1 | H01 | Knockout → plus de cartons totaux | 16 | N/A | N/A | n=16 < 20 (trop petit) |
| 2 | H02 | Knockout → plus de cartons après 70' | 16 | N/A | N/A | n=16 < 20 (trop petit) |
| 3 | H03 | Knockout → P(carton après 70') plus élevée | 16 | N/A | N/A | n=16 < 20 (trop petit) |
| 4 | H04 | Match nul → plus de cartons | 13 | N/A | N/A | n=13 < 20 (trop petit) |
| 5 | H05 | Match nul → plus de cartons après 70' | 13 | N/A | N/A | n=13 < 20 (trop petit) |
| 6 | H06 | Écart ≥3 buts → moins de cartons | 8 | N/A | N/A | n=8 < 20 (trop petit) |
| 7 | H07 | Carton rouge → moins de buts au total | 2 | N/A | N/A | n=2 < 20 (trop petit) |
| 8 | H09 | Knockout → plus de corners | 16 | N/A | N/A | n=16 < 20 (trop petit) |
| 9 | H10 | Match nul → plus de corners | 13 | N/A | N/A | n=13 < 20 (trop petit) |
| 10 | H12 | Écart ≥3 buts → moins de corners | 8 | N/A | N/A | n=8 < 20 (trop petit) |
| 11 | H17 | Knockout → P(but avant 10') plus élevée | 16 | N/A | N/A | n=16 < 20 (trop petit) |
| 12 | H18 | Match nul → P(but après 75') plus élevée | 13 | N/A | N/A | n=13 < 20 (trop petit) |
| 13 | H20 | Knockout → P(but après 75') plus élevée | 16 | N/A | N/A | n=16 < 20 (trop petit) |
| 14 | H26 | Knockout → BTTS plus fréquent | 16 | N/A | N/A | n=16 < 20 (trop petit) |
| 15 | H23 | Knockout → plus de fautes | 16 | N/A | N/A | n=16 < 20 (trop petit) |
| 16 | H08 | Plus de 2.5 buts → plus de cartons | 28 | 0.429 | 0.896 | Échoue BH FDR en discovery (p_bh=0.8958) |
| 17 | H11 | Plus de 2.5 buts → plus de corners | 28 | 0.737 | 0.896 | Échoue BH FDR en discovery (p_bh=0.8958) |
| 18 | H13 | But marqué >75' → plus de corners (match) | 31 | 0.821 | 0.896 | Échoue BH FDR en discovery (p_bh=0.8958) |
| 19 | H15 | Buts 0-15 min : fréquence vs uniforme (1/6) | 183 | 0.022 | 0.066 | Échoue BH FDR en discovery (p_bh=0.0662) |
| 20 | H25 | BTTS : taux en CDM vs 50% (base neutre) | 64 | 0.901 | 0.901 | Échoue BH FDR en discovery (p_bh=0.9007) |
| 21 | H27 | BTTS → plus de corners dans le match | 31 | 0.630 | 0.896 | Échoue BH FDR en discovery (p_bh=0.8958) |
| 22 | H21 | ≥25 fautes → plus de cartons totaux | 46 | 0.571 | 0.896 | Échoue BH FDR en discovery (p_bh=0.8958) |
| 23 | H22 | ≥25 fautes → plus de cartons après 70' | 46 | 0.656 | 0.896 | Échoue BH FDR en discovery (p_bh=0.8958) |
| 24 | H24 | Plus de fautes (>médiane) → moins de buts | 27 | 0.811 | 0.896 | Échoue BH FDR en discovery (p_bh=0.8958) |

---

## Légende des raisons de rejet

| Code | Signification |
|------|--------------|
| n < 20 | Effectif trop faible — test rejeté d'office sans calcul de p-value |
| Échoue BH | p-value corrigée BH ≥ 0.05 sur le set de découverte |
| Échoue validation | Pattern non reproduit sur l'édition de validation (2022) |
| Direction inversée | L'effet change de signe entre discovery et validation |

## Distribution des raisons

- **n < 20** : 15 pattern(s)
- **Échoue BH FDR** : 9 pattern(s)