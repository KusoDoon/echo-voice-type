# Patterns Rejetés — CDM Cartons / Corners / Timing des buts

> Total hypothèses testées : 40 (20 en discovery + 20 en validation)
> Total candidats rejetés (phase discovery) : 16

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
| 14 | H08 | Plus de 2.5 buts → plus de cartons | 28 | 0.429 | 0.601 | Échoue BH FDR en discovery (p_bh=0.6013) |
| 15 | H11 | Plus de 2.5 buts → plus de corners | 28 | 0.737 | 0.821 | Échoue BH FDR en discovery (p_bh=0.8212) |
| 16 | H13 | But marqué >75' → plus de corners (match) | 31 | 0.821 | 0.821 | Échoue BH FDR en discovery (p_bh=0.8212) |

---

## Légende des raisons de rejet

| Code | Signification |
|------|--------------|
| n < 20 | Effectif trop faible — test rejeté d'office sans calcul de p-value |
| Échoue BH | p-value corrigée BH ≥ 0.05 sur le set de découverte |
| Échoue validation | Pattern non reproduit sur l'édition de validation (2022) |
| Direction inversée | L'effet change de signe entre discovery et validation |

## Distribution des raisons

- **n < 20** : 13 pattern(s)
- **Échoue BH FDR** : 3 pattern(s)