# Tables of version 5

## The gate (frozen model)

```
E0a: seeds passing, all unit-cost and all profit-rate (50 and 50 seeds; errors 0 and 0)
  G1 rate of new plants near rbar              50   50
  G2 reverts to rbar                           50   50
  G3 price near the price of production        46   50
  G4 average rates apart                       50   50
  G5 demand served, capacity follows           50   50
  G6 the industry survives                     50   50
  every line                                   46   50
  E0a holds: at least 90% of seeds must pass every line in both populations
E0b: seeds passing, all unit-cost and all profit-rate (50 and 50 seeds; errors 0 and 0)
  G1 rate of new plants near rbar              46   48
  G2 reverts to rbar                           46   49
  G3 price near the price of production        50   50
  G4 average rates apart                       50   50
  G5 demand served, capacity follows           47   50
  G6 the industry survives                     50   50
  every line                                   46   48
  E0b holds: at least 90% of seeds must pass every line in both populations
```
Gate holds: True

## E1

| Cell | Share won, mixed | All unit-cost | All profit-rate | Beyond drift | Final capacity share | Through the price | Entry and exit | Accumulation | Demand lost | Gate (mixed, UC, PR) | Errors |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 0.98 [0.97, 0.99] | 0.51 [0.47, 0.55] | 0.51 [0.46, 0.55] | yes | 0.89 | +0.245 | +0.159 | +0.313 | 0.063 | 0.83, 0.93, 0.98 | 0 |
| beta_0.5 | 0.94 [0.91, 0.95] | 0.50 [0.46, 0.54] | 0.50 [0.46, 0.54] | yes | 0.75 | +0.194 | +0.070 | +0.178 | 0.050 | 0.96, 0.96, 0.96 | 0 |

## E2

| Cell | Share won, mixed | All unit-cost | All profit-rate | Beyond drift | Final capacity share | Through the price | Entry and exit | Accumulation | Demand lost | Gate (mixed, UC, PR) | Errors |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| beta_0 | 0.55 [0.48, 0.62] | 0.49 [0.42, 0.56] | 0.52 [0.45, 0.59] | no | 0.51 | +0.004 | +0.003 | +0.004 | 0.024 | 1.00, 1.00, 0.99 | 0 |
| beta_0.5 | 0.93 [0.88, 0.95] | 0.51 [0.44, 0.58] | 0.52 [0.45, 0.58] | yes | 0.75 | +0.192 | +0.072 | +0.177 | 0.051 | 0.96, 0.96, 0.96 | 0 |
| beta_3 | 0.98 [0.96, 0.99] | 0.52 [0.45, 0.58] | 0.59 [0.52, 0.66] | yes | 0.91 | +0.234 | +0.189 | +0.339 | 0.064 | 0.70, 0.93, 0.94 | 0 |

## E3

| Cell | Share won, mixed | All unit-cost | All profit-rate | Beyond drift | Final capacity share | Through the price | Entry and exit | Accumulation | Demand lost | Gate (mixed, UC, PR) | Errors |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| lam_1_T200 | 0.87 [0.82, 0.91] | 0.49 [0.42, 0.56] | 0.44 [0.37, 0.51] | yes | 0.73 | +0.211 | +0.052 | +0.103 | 0.077 | 0.52, 0.94, 0.61 | 0 |
| lam_1_T400 | 0.98 [0.95, 0.99] | 0.48 [0.41, 0.55] | 0.41 [0.34, 0.48] | yes | 0.94 | +0.315 | +0.132 | +0.203 | 0.048 | 0.98, 1.00, 0.99 | 0 |
| lam_0_T400 | 1.00 [0.98, 1.00] | 0.48 [0.41, 0.55] | 0.50 [0.43, 0.57] | yes | 0.99 | +0.292 | +0.197 | +0.355 | 0.038 | 1.00, 1.00, 1.00 | 0 |

## E6

| Cell | Share won, mixed | All unit-cost | All profit-rate | Beyond drift | Final capacity share | Through the price | Entry and exit | Accumulation | Demand lost | Gate (mixed, UC, PR) | Errors |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| invader_shaikh | 0.01 [0.00, 0.04] | – | 0.00 [0.00, 0.02] | – | 0.10 | +0.053 | +0.014 | +0.060 | 0.046 | 0.92, –, 0.95 | 0 |
| invader_okishio | 1.00 [0.98, 1.00] | 1.00 [0.98, 1.00] | – | – | 1.00 | +0.016 | +0.017 | +0.028 | 0.059 | 0.87, 0.88, – | 0 |

## E7

| Cell | Share won, mixed | All unit-cost | All profit-rate | Beyond drift | Final capacity share | Through the price | Entry and exit | Accumulation | Demand lost | Gate (mixed, UC, PR) | Errors |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| knowledge_true | 1.00 [0.98, 1.00] | 0.51 [0.44, 0.57] | 0.47 [0.40, 0.54] | yes | 0.89 | +0.241 | +0.162 | +0.316 | 0.058 | 0.83, 0.94, 0.96 | 0 |
| knowledge_none | 0.04 [0.02, 0.07] | 0.47 [0.40, 0.54] | 0.54 [0.47, 0.61] | yes | 0.45 | -0.026 | -0.006 | -0.053 | 0.000 | 0.94, 0.64, 1.00 | 0 |
| knowledge_true_beta_0.5 | 0.99 [0.97, 1.00] | 0.53 [0.46, 0.60] | 0.57 [0.51, 0.64] | yes | 0.80 | +0.221 | +0.084 | +0.225 | 0.053 | 0.94, 0.95, 0.96 | 0 |
| knowledge_none_beta_0.5 | 0.15 [0.11, 0.20] | 0.52 [0.45, 0.59] | 0.45 [0.38, 0.52] | yes | 0.47 | -0.015 | -0.002 | -0.027 | 0.000 | 1.00, 0.99, 1.00 | 0 |

## robustness

| Cell | Share won, mixed | All unit-cost | All profit-rate | Beyond drift | Final capacity share | Through the price | Entry and exit | Accumulation | Demand lost | Gate (mixed, UC, PR) | Errors |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| reserve_flow | 1.00 [0.98, 1.00] | 0.51 [0.44, 0.58] | 0.53 [0.46, 0.60] | yes | 0.98 | +0.290 | +0.199 | +0.344 | 0.122 | 0.06, 0.01, 0.56 | 0 |
| reserve_all_funds | 0.88 [0.82, 0.91] | 0.47 [0.40, 0.54] | 0.50 [0.43, 0.57] | yes | 0.83 | +0.117 | +0.218 | +0.219 | 0.088 | 0.00, 0.00, 0.01 | 0 |
| no_overtime | 0.89 [0.83, 0.92] | 0.51 [0.44, 0.57] | 0.44 [0.37, 0.51] | yes | 0.78 | +0.232 | +0.088 | +0.148 | 0.099 | 0.41, 0.46, 0.74 | 0 |
| entry_lowest | 0.99 [0.96, 1.00] | 0.50 [0.43, 0.57] | 0.48 [0.41, 0.55] | yes | 0.72 | +0.203 | +0.038 | +0.163 | 0.010 | 0.98, 0.95, 0.99 | 0 |
| private_designs | 0.91 [0.86, 0.94] | 0.41 [0.35, 0.48] | 0.46 [0.39, 0.53] | yes | 0.88 | +0.182 | +0.200 | +0.337 | 0.132 | 0.04, 0.02, 0.17 | 0 |
| firms_6 | 0.94 [0.90, 0.97] | 0.48 [0.42, 0.55] | 0.52 [0.45, 0.58] | yes | 0.88 | +0.178 | +0.214 | +0.455 | 0.084 | 0.62, 0.61, 0.93 | 0 |
| payout_0.5 | 0.98 [0.95, 0.99] | 0.50 [0.43, 0.57] | 0.55 [0.48, 0.62] | yes | 0.85 | +0.230 | +0.132 | +0.271 | 0.057 | 0.63, 0.21, 0.89 | 0 |
| chi_0.5 | 0.97 [0.94, 0.99] | 0.45 [0.38, 0.52] | 0.43 [0.37, 0.50] | yes | 0.64 | +0.140 | +0.027 | +0.116 | 0.029 | 0.98, 0.99, 1.00 | 0 |
| entry_label_share | 0.99 [0.97, 1.00] | 0.46 [0.39, 0.53] | 0.47 [0.40, 0.54] | yes | 0.90 | +0.247 | +0.162 | +0.304 | 0.062 | 0.84, 0.94, 0.97 | 0 |
| firms_60 | 1.00 [0.93, 1.00] | 0.40 [0.28, 0.54] | 0.46 [0.33, 0.60] | yes | 0.82 | +0.208 | +0.130 | +0.173 | 0.012 | 1.00, 0.96, 1.00 | 0 |

## Hypotheses

### H1

- baseline: 0.98 [0.97, 0.99], beyond drift True
- beta_0.5: 0.94 [0.91, 0.95], beyond drift True
- true: 1.00 [0.98, 1.00], beyond drift True
- true, beta 0.5: 0.99 [0.97, 1.00], beyond drift True
- none: 0.04 [0.02, 0.07], beyond drift True
- none, beta 0.5: 0.15 [0.11, 0.20], beyond drift True
- E6, one shaikh invader: mutant's final share 0.099 [0.085, 0.114] against 0.036 [0.031, 0.041] in its control; invades (share > 0.1) in 0.33 of seeds against 0.07
- E6, one okishio invader: mutant's final share 0.000 [0.000, 0.000] against 0.033 [0.029, 0.038] in its control; invades (share > 0.1) in 0.00 of seeds against 0.03
- Verdict: met

### H2

- beta = 0: 0.55 [0.48, 0.62], beyond drift False
- beta = 0.5: 0.93 [0.88, 0.95], beyond drift True
- beta = 1.5: 0.98 [0.97, 0.99], beyond drift True
- beta = 3: 0.98 [0.96, 0.99], beyond drift True
- Verdict: met (needs the bias: True; keeps growing from 1.5 to 3: False)

### H3

- knowledge_none: change of the sales share through the price -0.026 [-0.028, -0.024], through entry and exit -0.006 [-0.009, -0.003], capacity share through accumulation -0.053 [-0.057, -0.049]; share won 0.04 [0.02, 0.07]
- knowledge_none_beta_0.5: change of the sales share through the price -0.015 [-0.016, -0.014], through entry and exit -0.002 [-0.004, 0.001], capacity share through accumulation -0.027 [-0.029, -0.024]; share won 0.15 [0.11, 0.20]
- E1 baseline: through the price 0.245 [0.239, 0.252], entry and exit 0.159 [0.150, 0.167], accumulation 0.313 [0.301, 0.325]
- E1 beta_0.5: through the price 0.194 [0.185, 0.203], entry and exit 0.070 [0.065, 0.076], accumulation 0.178 [0.167, 0.189]
- Verdict: met

### H5a

- lambda = 0, 200 periods (E1): 0.98 [0.97, 0.99]
- lambda = 1, 200 periods: 0.87 [0.82, 0.91], beyond drift True
- lambda = 1, 400 periods: 0.98 [0.95, 0.99], beyond drift True
- lambda = 0, 400 periods: 1.00 [0.98, 1.00]
- Verdict: met (slower at 200: True; higher at 400 than at 200: True)

### H5b

- hurdle of the profit-rate label at its orders, lambda = 0: 0.238 [0.233, 0.242]
- lambda = 1: 0.180 [0.179, 0.182]
- Verdict: met

### H6a and H6b

- E1 baseline: expected rate of the profit-rate label 0.238 [0.233, 0.242], realised 0.144 [0.143, 0.144], gap 0.094 [0.090, 0.098]
- E1 baseline: realised net of write-offs, profit-rate 0.132 [0.132, 0.133], unit-cost 0.136 [0.135, 0.136], difference -0.003 [-0.004, -0.003]; before write-offs 0.144 [0.143, 0.144] and 0.139 [0.139, 0.140]
- E1 beta_0.5: expected rate of the profit-rate label 0.189 [0.187, 0.191], realised 0.137 [0.137, 0.138], gap 0.052 [0.050, 0.054]
- E1 beta_0.5: realised net of write-offs, profit-rate 0.131 [0.131, 0.131], unit-cost 0.133 [0.133, 0.134], difference -0.002 [-0.003, -0.002]; before write-offs 0.137 [0.137, 0.138] and 0.136 [0.136, 0.137]
- Verdict H6a: met; H6b: met

### H7

- E1 baseline, all unit-cost: price of production at the end 102.8 [102.4, 103.1], rate at the initial price 0.153 [0.152, 0.154]
- E1 baseline, all profit-rate: price of production at the end 77.8 [77.6, 77.9], rate at the initial price 0.257 [0.256, 0.258]
- E1 baseline, mixed: price of production at the end 92.2 [91.7, 92.8], rate at the initial price 0.188 [0.186, 0.190]
- E1 beta_0.5, all unit-cost: price of production at the end 81.3 [81.0, 81.6], rate at the initial price 0.225 [0.224, 0.226]
- E1 beta_0.5, all profit-rate: price of production at the end 63.8 [63.7, 63.9], rate at the initial price 0.331 [0.330, 0.332]
- E1 beta_0.5, mixed: price of production at the end 71.0 [70.7, 71.4], rate at the initial price 0.279 [0.277, 0.282]
- Verdict: not met

