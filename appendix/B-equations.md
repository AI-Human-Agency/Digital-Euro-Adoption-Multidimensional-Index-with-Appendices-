# Appendix B. Equations



[← Back to paper](../PAPER.md)

## Example 1 – Min–Max Normalization

The base equation for min–max normalization of numerical datasets on the 1–100 scale (Equation 1) is:

$$
\begin{aligned}
\text{Min–Max Rescaling}\ (1\text{–}100) = [(X - \text{Min}) / (\text{Max} - \text{Min})] \times 99 + 1
\end{aligned}
$$

Where:

- *X*: raw value of the indicator for a given country
- *Min*: minimum observed value of the indicator across all countries
- *Max*: maximum observed value of the indicator across all countries
- (*X* − *Min*) / (*Max* − *Min*): normalized position of *X* on a 0–1 scale

### A. Numerical Datasets

The Eurozone member with the lowest raw value gets a score of 1, the highest gets a score of 100, and others are scaled proportionally. For example, if data access ranges from 65% (Country B) to 99% (Country C):

- Country B gets a score of 1
- Country C gets a score of 100
- A country like Country A (87%) scores around 64.99

$$
\begin{aligned}
\text{Min–Max Rescaling}\ (1\text{–}100) = [(87 - 65) / (99 - 65)] \times 99 + 1 \\
= (22 / 34) \times 99 + 1 \\
= 63.99 + 1 \\
= 64.99
\end{aligned}
$$

Country A’s score is 64.99.

### B. Categorical and Ordinal Datasets

The country with the lowest average trust score receives a score of 1, the highest gets a score of 100, and others are scaled proportionally. In Country A, if regarding the digital euro:

- 15% “strongly trust,”
- 30% “trust,”
- 25% are “neutral,”
- 20% “distrust,”
- 10% “strongly distrust,”

then the weighted score is calculated as:

$$
\begin{aligned}
(15 \times 5) + (30 \times 4) + (25 \times 3) + (20 \times 2) + (10 \times 1) = 320
\end{aligned}
$$

Average score (Country A) = 320 / 100 = 3.2

If the observed average scores across all countries range from 2.6 (*Min*) to 4.1 (*Max*), normalization gives:

$$
\begin{aligned}
\text{Score (Country A)} = [(3.2 - 2.6) / (4.1 - 2.6)] \times 99 + 1 \\
= (0.6 / 1.5) \times 99 + 1 \\
= 39.6 + 1 \\
= 40.6
\end{aligned}
$$

Country A’s trust score is 40.6.

## Example 2 – Equal Weighting Scheme

### A. Sub-Index Score Calculation

The base equation (Equation 2) is:

$$
\begin{aligned}
\text{Score} (D_{i}) = (1 / n_{i}) \times (x_{i1} + x_{i2} + \dots + x_{in_{i}})
\end{aligned}
$$

Where:

- *Score* (D<sub>i</sub>): final score of dimension *i* (sub-index)
- *n*<sub>i</sub>: number of indicators in dimension *i*
- *x*<sub>ij</sub>: normalized score of indicator *j* in dimension *i*
- Σ: sum of all normalized indicator scores in dimension *i*
- 1 / *n*<sub>i</sub>: equal weight applied to each indicator (simple average)

For a dimension with four indicators (e.g., D<sub>1</sub>), it is applied as:

$$
\begin{aligned}
\text{Score} (D_{1}) = (1 / 4) \times (x_{1} + x_{2} + x_{3} + x_{4})
\end{aligned}
$$

The four indicators’ scores are:

- Digital skills and literacy (80)
- Financial literacy (70)
- CBDC awareness (75)
- Digitalization of the economy (85)

Thus:

$$
\begin{aligned}
\text{Score} (D_{1}) = (1 / 4) \times (80 + 70 + 75 + 85) \\
\text{Score} (D_{1}) = (1 / 4) \times 310 \\
\text{Score} (D_{1}) = 310 / 4 \\
\text{Score} (D_{1}) = 77.5
\end{aligned}
$$

The score of dimension D<sub>1</sub> is 77.5.

### B. Final Index Score Calculation

The base equation (Equation 3) is:

$$
\begin{aligned}
\text{Final Index Score} = (1 / m) \times [\text{Score} (D_{1}) + \text{Score} (D_{2}) + \dots + \text{Score} (D_{m})]
\end{aligned}
$$

Where:

- *Index Score*: final overall score
- *m*: number of dimensions (sub-indices)
- *Score* (D<sub>i</sub>): score of dimension *i*

If there are four dimensions (*m* = 4) and the sub-index scores are:

- *Score* (D<sub>1</sub>) = 77.5
- *Score* (D<sub>2</sub>) = 82.0
- *Score* (D<sub>3</sub>) = 68.5
- *Score* (D<sub>4</sub>) = 74.0

Then the index score is calculated as:

$$
\begin{aligned}
\text{Index Score} = (1 / 4) \times (77.5 + 82.0 + 68.5 + 74.0) \\
\text{Index Score} = (1 / 4) \times 302.0 \\
\text{Index Score} = 302.0 / 4 \\
\text{Index Score} = 75.5
\end{aligned}
$$

The final index score is 75.5.

## Example 3 – Aggregation Methods for the Final Index Score

### A. Arithmetic Mean Aggregation Method

The base equation for computing the arithmetic mean aggregation method (equal weights across dimensions) for the final index score (Equation 3) is:

$$
\begin{aligned}
\text{Index Score} = (1 / m) \times [\text{Score} (D_{1}) + \text{Score} (D_{2}) + \dots + \text{Score} (D_{m})]
\end{aligned}
$$

Where:

- *m*: total number of dimensions included in the index
- *Score* (D<sub>i</sub>): individual score of dimension *i* (a sub-index)
- Σ: the total sum of all dimension scores
- 1 / *m*: indicates that each dimension is given equal weight; the total is divided by the number of dimensions to produce an average

For Country C, with the values:

- *Score* (D<sub>1</sub>) = 0.82
- *Score* (D<sub>2</sub>) = 0.78
- *Score* (D<sub>3</sub>) = 0.75
- *Score* (D<sub>4</sub>) = 0.80

the formula is applied as follows:

$$
\begin{aligned}
\text{Index Score (Country C)} = (1 / 4) \times [\text{Score} (D_{1}) + \text{Score} (D_{2}) + \text{Score} (D_{3}) + \text{Score} (D_{4})] \\
\text{Index Score (Country C)} = (1 / 4) \times (0.82 + 0.78 + 0.75 + 0.80) \\
\text{Index Score (Country C)} = (1 / 4) \times 3.15 \\
\text{Index Score (Country C)} = 3.15 / 4 \\
\text{Index Score (Country C)} = 0.7875
\end{aligned}
$$

The final index score for Country C is 0.7875, or 78.75.

### B. Geometric Mean Aggregation Method

The base equation for computing the geometric mean aggregation method (equal weights across dimensions) for the final index score (Equation 4) is:

$$
\begin{aligned}
\text{Index Score} (GM) = [\text{Score} (D_{1}) \times \text{Score} (D_{2}) \times \dots \times \text{Score} (D_{m})]^{1/m}
\end{aligned}
$$

Where:

- *Score* (D<sub>i</sub>): the score of dimension *i*
- *m*: total number of dimensions in the index
- ∏ (product symbol): multiply all the dimension scores together
- 1/*m* (root): take the *m*th root of the product to ensure equal contribution from each dimension

For Country C, with:

- *Score* (D<sub>1</sub>) = 0.82
- *Score* (D<sub>2</sub>) = 0.78
- *Score* (D<sub>3</sub>) = 0.75
- *Score* (D<sub>4</sub>) = 0.80

the formula is applied as follows:

$$
\begin{aligned}
\text{Index Score (Country C)} = (0.82 \times 0.78 \times 0.75 \times 0.80)^{1/4} \\
\text{Index Score (Country C)} = (0.38304)^{0.25} \\
\text{Index Score (Country C)} \approx 0.783
\end{aligned}
$$

The final index score for Country C is 0.783, or 78.3.