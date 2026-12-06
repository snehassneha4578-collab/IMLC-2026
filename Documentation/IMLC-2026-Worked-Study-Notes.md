# IMLC 2026 — Qualification Round
## Worked Study Notes: Problems A–E

IMPORTANT:
These notes are for learning and checking your own work.
Verify all questions, symbols and conditions against the official question paper.
Do not submit AI-generated answers unchanged.

---

# Problem A — Machine Learning Lifecycle

## Activity classification

| Activity | Lifecycle stage |
|---|---|
| Collect 10,000 labelled speech, music and alarm recordings | Data collection |
| Adjust model parameters | Training |
| Test using unseen recordings | Evaluation |
| Install the model in the school | Deployment |
| Predict whether a new sound is an alarm | Inference |
| Label newly recorded sounds and adjust the model | Data collection and training |

## Which activities involve actual learning?

The activities that involve learning are:

1. Adjusting model parameters during training.
2. Updating the model using newly labelled recordings during retraining.

Explanation:
A model learns when its internal parameters are adjusted using training examples.
Evaluation measures performance. Deployment installs the model, and inference
uses the trained model to make predictions.

---

# Problem B — Greenhouse Decision Tree

## Initial decision tree

1. If temperature > 28°C: OPEN.
2. Otherwise, if humidity > 70%: OPEN.
3. Otherwise: KEEP CLOSED.

## Given input

Temperature = 26°C
Humidity = 68%

Check:
26 is not greater than 28.
68 is not greater than 70.

Prediction: KEEP CLOSED.

## Additional CO2 training examples

| Temperature | Humidity | CO2 (ppm) | Action |
|---:|---:|---:|---|
| 31°C | 60% | 700 | OPEN |
| 26°C | 75% | 650 | OPEN |
| 25°C | 60% | 800 | KEEP CLOSED |
| 27°C | 68% | 1100 | KEEP CLOSED |
| 24°C | 55% | 1400 | OPEN |
| 22°C | 50% | 1550 | OPEN |

## One decision tree fitting all six examples

1. If temperature > 28°C: OPEN.
2. Otherwise, if humidity > 70%: OPEN.
3. Otherwise, if CO2 > 1250 ppm: OPEN.
4. Otherwise: KEEP CLOSED.

The threshold of 1250 ppm separates the supplied lower CO2 values
(800 and 1100 ppm) from the higher values (1400 and 1550 ppm).

Note:
This rule fits the six supplied examples. It is not a validated
real-world greenhouse safety controller.

---

# Problem C — Model Fitting and Regularization

## Given data

x = [0, 1, 2, 3]
y = [1, 3.2, 4.8, 7]

Model M1:
M1(x) = 0.2x^3 - 0.9x^2 + 2.9x + 1

Model M2:
M2(x) = 2x + 1

Lambda = 1.

Scoring formula:

J = Sum of squared errors + Lambda * Sum of squared coefficients

The regularization penalty includes coefficients of x, x^2 and x^3,
not the constant term.

## Model M1

| x | Actual y | M1 prediction |
|---:|---:|---:|
| 0 | 1 | 1 |
| 1 | 3.2 | 3.2 |
| 2 | 4.8 | 4.8 |
| 3 | 7 | 7 |

SSE(M1) = 0.

Penalty:

P(M1) = (0.2)^2 + (-0.9)^2 + (2.9)^2

P(M1) = 0.04 + 0.81 + 8.41 = 9.26

Therefore:

J(M1) = 0 + 9.26 = 9.26.

## Model M2

| x | Actual y | M2 prediction |
|---:|---:|---:|
| 0 | 1 | 1 |
| 1 | 3.2 | 3 |
| 2 | 4.8 | 5 |
| 3 | 7 | 7 |

SSE(M2):

= (1-1)^2 + (3.2-3)^2 + (4.8-5)^2 + (7-7)^2

= 0 + 0.04 + 0.04 + 0

= 0.08.

Penalty:

P(M2) = 0^2 + 0^2 + 2^2 = 4.

Therefore:

J(M2) = 0.08 + 4 = 4.08.

## Model selection

J(M1) = 9.26.
J(M2) = 4.08.

Since 4.08 < 9.26, M2 is selected.

Explanation:
M1 has zero training error, but its larger coefficients result in
a higher regularization penalty. M2 has a small prediction error
but a lower overall regularized score.

Regularization discourages unnecessarily large coefficients and
helps control model complexity.

---

# Problem D — Mathematical Optimization and Regularization

## Given objective function

L(t) = -rt + beta*t^2

where r > 0 and beta > 0.

## Part 1 — Find the minimizing value of t

Differentiate:

dL/dt = -r + 2*beta*t

Set the derivative equal to zero:

-r + 2*beta*t = 0

2*beta*t = r

Therefore:

t* = r/(2*beta).

## Verify that it is a minimum

Second derivative:

d2L/dt2 = 2*beta.

Since beta > 0:

d2L/dt2 > 0.

Therefore, t* is the minimizing value.

## Part 2 — Find the minimum loss

Substitute t* = r/(2*beta):

L(t*) = -r*(r/(2*beta)) + beta*(r/(2*beta))^2

= -r^2/(2*beta) + r^2/(4*beta)

Therefore:

L(t*) = -r^2/(4*beta).

## Part 3 — Limits

As beta approaches zero from the positive side:

t* = r/(2*beta) approaches infinity.

As beta approaches infinity:

t* approaches zero.

For the minimum loss:

As beta approaches zero from the positive side,
L(t*) approaches negative infinity.

As beta approaches infinity,
L(t*) approaches zero from below.

## Part 4 — Guarantee condition

Given:

0 < r <= r_max.

We require:

t* <= T.

Substitute:

r/(2*beta) <= T.

Since beta and T are positive:

beta >= r/(2*T).

For this condition to hold for every r up to r_max,
the necessary and sufficient condition is:

beta >= r_max/(2*T).

## Connection to Problem C

Problem C uses a regularization penalty to discourage large model coefficients.

Problem D uses beta to penalize large values of t.
Increasing beta decreases the optimal t.

Both demonstrate how a penalty controls magnitude or complexity.

---

# Problem E — LLMs in Rural Nepalese Agriculture

## Three opportunities

1. Local-language assistance:
   Farmers may ask questions and receive explanations in languages
   they understand.

2. Accessible agricultural information:
   LLMs can help explain general information about crops, irrigation,
   pests and farming practices.

3. Decision support:
   LLMs can help farmers understand possible actions and identify
   situations that require professional agricultural advice.

## Three risks

1. Incorrect information:
   An LLM may generate inaccurate advice about pesticides, diseases
   or irrigation.

2. Local knowledge limitations:
   Advice may not match Nepal's local climate, soil, crops or
   agricultural conditions.

3. Connectivity and accessibility:
   Internet availability, language limitations and digital literacy
   can prevent some farmers from using the system effectively.

## Possible safeguards

- Use verified agricultural information from trusted local sources.
- Ask for relevant crop, location and environmental details.
- Clearly communicate uncertainty.
- Refer dangerous or uncertain cases to qualified agricultural experts.
- Do not invent pesticide dosages or treatment instructions.

---

# Formula Revision Sheet

## Problem C

Sum of Squared Errors:

SSE = Sum (y_i - predicted_y_i)^2

Regularized score:

J = SSE + lambda * Sum(w_j^2)

## Problem D

Objective:

L(t) = -rt + beta*t^2

First derivative:

L'(t) = -r + 2*beta*t

Second derivative:

L''(t) = 2*beta

Optimal value:

t* = r/(2*beta)

Minimum loss:

L(t*) = -r^2/(4*beta)

Guarantee:

beta >= r_max/(2*T)

---

# Final Verification Checklist

- [ ] Compare every solution with the original question paper.
- [ ] Verify the symbols and numerical values.
- [ ] Understand each mathematical derivation.
- [ ] Check all five diagrams and four Problem D graphs.
- [ ] Write the final responses in your own words.
- [ ] Combine the final work into one PDF.
- [ ] Check the official file format and 10 MB limit.
- [ ] Verify eligibility and submission rules before submitting.

END OF STUDY NOTES
