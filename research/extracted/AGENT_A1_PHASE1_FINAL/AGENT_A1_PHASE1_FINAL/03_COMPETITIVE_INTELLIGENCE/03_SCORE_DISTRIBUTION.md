# Score Distribution Analysis (`N = 141` Full Board at `11:40 IST`, `SRC-02`)

- **Best Observed (`11:40 IST`):** `150.3 s` (`90.69%` improvement over `1614.1 s` baseline)
- **Best Observed (`15:02 IST`, `SRC-05`):** `136.1 s` (`91.57%` improvement over `1614.1 s` baseline)
- **Second / Third (`11:40 IST`):** `151.8 s` (`+1.5 s`), `153.7 s` (`+3.4 s`)
- **Quartiles (`11:40 IST`):** `Q1 = 198.25 s` | `Median = 246.40 s` | `Q3 = 509.00 s` | `IQR = 310.75 s`
- **Mean / Std Dev (`N = 141`):** `Mean = 810.31 s` | `Std = 4416.79 s` *(heavily right-skewed by one `52530.9 s` outlier and `>1000 s` multi-miss runs)*
- **Baseline & Penalty Clustering (`N = 141`):**
  - Below baseline (`< 1614.1 s`): **`138 / 141` (`97.9%`)**
  - Sub-300 s (likely 0 missed commits): **`88 / 141` (`62.4%`)**
  - Within 5% of `150.3 s` (`<= 157.8 s`): **`3` teams**
  - Within 10% of `150.3 s` (`<= 165.3 s`): **`5` teams**
  - Within 20% of `150.3 s` (`<= 180.4 s`): **`16` teams**
- **Noticeable Jump:** Between `300 s` and `500+ s`, scores jump in `~300 s` increments, directly reflecting 1, 2, or 3+ missed commits (`300 s` penalty each).
