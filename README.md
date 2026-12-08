# IMLC 2026 — Complete Qualification Round Study Guide

**Topics A–E | Explanations | Formulas | Worked Calculations | 14 Diagrams and Graphs | Interactive Streamlit Study Studio**

<badge color="success">Study guide</badge>

**🚀 Interactive Study Studio:** [Open the IMLC 2026 Streamlit App](ADD_YOUR_STREAMLIT_APP_URL_AFTER_DEPLOYMENT)

**Repository:** [IMLC-2026 on GitHub](https://github.com/snehassneha4578-collab/IMLC-2026)

---

# Contents

1. [Project Overview](#1-project-overview)
2. [Problem A — Machine Learning Lifecycle](#2-problem-a--machine-learning-lifecycle)
3. [Problem B — Greenhouse Decision Tree](#3-problem-b--greenhouse-decision-tree)
4. [Problem C — Model Fitting and Regularization](#4-problem-c--model-fitting-and-regularization)
5. [Problem D — Price of Drift](#5-problem-d--price-of-drift)
6. [Problem E — LLMs in Farming](#6-problem-e--llms-in-farming)
7. [Complete Visual Gallery](#7-complete-visual-gallery)
8. [Project Structure](#8-project-structure)
9. [Python Scripts and Graph Generation](#9-python-scripts-and-graph-generation)
10. [Study and Verification Notes](#10-study-and-verification-notes)

---

# 1. Project Overview

This repository contains organized study material for the five problems in the IMLC 2026 Qualification Round.

Each problem includes:

- Concept explanations.
- Relevant definitions and observations.
- Mathematical formulas.
- Step-by-step calculations.
- Final results.
- Diagrams and graphs placed alongside the relevant explanation.
- Supporting Python scripts.

The project also includes an interactive Streamlit study application for exploring the problems, formulas, calculations, visual gallery and knowledge checks.

| Problem | Topic | Main concepts |
|---|---|---|
| A | Machine Learning Lifecycle | Training, evaluation, deployment, inference and feedback |
| B | Greenhouse Decision Tree | Conditions, classification and decision logic |
| C | Model Fitting and Regularization | SSE, penalty, objective function and model selection |
| D | Price of Drift | Quadratic optimization, derivatives and constraints |
| E | LLMs in Farming | Opportunities, risks and responsible AI |

---

# 2. Problem A — Machine Learning Lifecycle

## 2.1 Concept

The machine learning lifecycle describes the stages involved in developing, deploying and maintaining a machine learning model.

A model is not finished after training. It must be evaluated, deployed, monitored and improved when necessary.

## 2.2 Main stages

1. **Data Collection:** Gather relevant and representative data.
2. **Data Preparation:** Clean, validate and transform the collected data.
3. **Model Training:** Train an algorithm using prepared data.
4. **Model Evaluation:** Test the model using suitable unseen data.
5. **Deployment:** Make the evaluated model available for practical use.
6. **Inference:** Use the deployed model to predict outputs for new inputs.
7. **Monitoring:** Observe performance and detect changes.
8. **Feedback and Retraining:** Use new data and feedback to improve the model when justified.

## 2.3 Machine Learning Lifecycle Diagram

![Problem A — Machine Learning Lifecycle](Calculations/Graphs/Problem-A-ML-Lifecycle.png)

*Figure A1. Complete machine learning lifecycle, showing the progression from data collection to deployment and monitoring.*

## 2.4 Feedback and Retraining Loop

![Problem A — Feedback and Retraining Loop](Calculations/Graphs/Problem-A-Feedback-Retraining-Loop.png)

*Figure A2. Feedback from model predictions and monitoring can inform data updates and future retraining.*

## 2.5 Important explanation

- Training teaches the model patterns from data.
- Evaluation checks whether the model generalizes to unseen examples.
- Deployment makes the model available to users or applications.
- Inference produces predictions from new inputs.
- Monitoring helps identify performance degradation and data drift.
- Retraining may improve the model using updated data.

## 2.6 Conclusion

The machine learning lifecycle is continuous. Monitoring and feedback help maintain model performance after deployment.

---

# 3. Problem B — Greenhouse Decision Tree

## 3.1 Concept

A decision tree is a flow-based model that uses conditions to reach a decision.

In this greenhouse example, temperature and humidity are used to decide whether the greenhouse should be opened or kept closed.

## 3.2 Given conditions

Let:

- \(T\) = Temperature in °C.
- \(H\) = Relative humidity in %.

The original rules are:

1. If temperature is greater than 28°C, choose OPEN.
2. Otherwise, if humidity is greater than 70%, choose OPEN.
3. Otherwise, choose KEEP CLOSED.

## 3.3 Mathematical representation

\[
D(T,H)=
\begin{cases}
OPEN, & T>28\\
OPEN, & T\leq28 \text{ and } H>70\\
KEEP\ CLOSED, & T\leq28 \text{ and } H\leq70
\end{cases}
\]

## 3.4 Greenhouse Decision Tree

![Problem B — Greenhouse Decision Tree](Calculations/Graphs/Problem-B-Greenhouse-Decision-Tree.png)

*Figure B1. Decision tree showing the temperature and humidity conditions and their corresponding decisions.*

## 3.5 Sensor Decision Flow

![Problem B — Sensor Decision Flow](Calculations/Graphs/Problem-B-Sensor-Decision-Flow.png)

*Figure B2. Sensor readings are processed through sequential decision conditions.*

## 3.6 Step-by-step decision method

**Step 1:** Read the temperature.

**Step 2:** Check whether \(T>28\).

- If true, select OPEN.
- If false, continue to the humidity condition.

**Step 3:** Check whether \(H>70\).

- If true, select OPEN.
- If false, select KEEP CLOSED.

## 3.7 Additional CO₂ condition

An illustrative extension for residual cases is:

\[
CO_2>1250\text{ ppm}
\]

If this condition is true, select OPEN; otherwise, select KEEP CLOSED.

This extension is an example of adding another decision condition. It is not a validated greenhouse safety rule. Real control systems require crop-specific thresholds, calibrated sensors and independent safety mechanisms.

## 3.8 Important observations

- The order of conditions matters.
- \(T=28\) does not satisfy \(T>28\).
- \(H=70\) does not satisfy \(H>70\).
- Decision trees are easy to interpret because each decision follows a clear path.

## 3.9 Conclusion

A decision tree converts sensor readings into understandable decisions using sequential logical conditions.

---

# 4. Problem C — Model Fitting and Regularization

## 4.1 Concept

Model fitting attempts to make predicted values close to observed values.

Regularization adds a penalty for model complexity. It helps prevent unnecessarily complex models from being selected only because they fit the training data closely.

## 4.2 Given dataset

| Input \(x\) | Actual output \(y\) |
|---:|---:|
| 0 | 1.0 |
| 1 | 3.2 |
| 2 | 4.8 |
| 3 | 7.0 |

Two candidate models are given:

\[
M_1(x)=0.2x^3-0.9x^2+2.9x+1
\]

\[
M_2(x)=2x+1
\]

## 4.3 Important formula — Sum of Squared Errors

The prediction error is:

\[
e_i=y_i-\hat y_i
\]

The Sum of Squared Errors is:

\[
\boxed{SSE=\sum_{i=1}^{n}(y_i-\hat y_i)^2}
\]

A smaller SSE indicates that the predictions are closer to the actual observations.

## 4.4 Regularized objective function

The objective function used in this example is:

\[
\boxed{J(M)=SSE(M)+P(M)}
\]

where:

- \(SSE(M)\) represents prediction error.
- \(P(M)\) represents the specified complexity penalty.
- \(J(M)\) represents the total regularized score.

## 4.5 Model M1 — Step-by-step calculation

Given:

\[
M_1(x)=0.2x^3-0.9x^2+2.9x+1
\]

Calculate predictions:

For \(x=0\):

\[
M_1(0)=1
\]

For \(x=1\):

\[
M_1(1)=0.2-0.9+2.9+1=3.2
\]

For \(x=2\):

\[
M_1(2)=1.6-3.6+5.8+1=4.8
\]

For \(x=3\):

\[
M_1(3)=5.4-8.1+8.7+1=7
\]

Predictions match the given observations.

Therefore:

\[
SSE(M_1)=0
\]

The complexity penalty is:

\[
P(M_1)=0.2^2+(-0.9)^2+2.9^2
\]

\[
=0.04+0.81+8.41
\]

\[
\boxed{P(M_1)=9.26}
\]

The regularized score is:

\[
J(M_1)=0+9.26
\]

\[
\boxed{J(M_1)=9.26}
\]

## 4.6 Model M2 — Step-by-step calculation

Given:

\[
M_2(x)=2x+1
\]

Calculate predictions:

| \(x\) | Actual \(y\) | Predicted \(\hat y\) | Error |
|---:|---:|---:|---:|
| 0 | 1.0 | 1 | 0 |
| 1 | 3.2 | 3 | 0.2 |
| 2 | 4.8 | 5 | -0.2 |
| 3 | 7.0 | 7 | 0 |

Calculate SSE:

\[
SSE(M_2)=0^2+(0.2)^2+(-0.2)^2+0^2
\]

\[
=0+0.04+0.04+0
\]

\[
\boxed{SSE(M_2)=0.08}
\]

The complexity penalty is:

\[
P(M_2)=2^2
\]

\[
\boxed{P(M_2)=4}
\]

The regularized score is:

\[
J(M_2)=0.08+4
\]

\[
\boxed{J(M_2)=4.08}
\]

## 4.7 Final model comparison

| Quantity | Model M1 | Model M2 |
|---|---:|---:|
| SSE | 0.00 | 0.08 |
| Complexity penalty | 9.26 | 4.00 |
| Regularized score | 9.26 | 4.08 |

Since:

\[
J(M_2)<J(M_1)
\]

\[
\boxed{\text{Select Model M2}}
\]

**Interpretation:** M1 fits the four observations exactly, but its complexity penalty is larger. Under the specified regularized objective, M2 is preferred.

## 4.8 Prediction Comparison Graph

![Problem C — Prediction Comparison](Calculations/Graphs/Problem-C-Prediction-Comparison.png)

*Figure C1. Comparison of actual observations and predictions from M1 and M2.*

## 4.9 Residual Error Graph

![Problem C — Residual Error Plot](Calculations/Graphs/Problem-C-Residual-Error-Plot.png)

*Figure C2. Residuals represent the difference between actual and predicted values.*

## 4.10 Regularized Score Graph

![Problem C — Regularized Score](Calculations/Graphs/Problem-C-Regularized-Score.png)

*Figure C3. Comparison of the regularized objective values of the two candidate models.*

## 4.11 Important observations

- A complex model may fit training data exactly but still receive a large penalty.
- Regularization balances prediction accuracy and model complexity.
- The selected model depends on the specified penalty definition.
- The same penalty convention must be used consistently when comparing models.

## 4.12 Conclusion

Model M2 is preferred because its regularized score of 4.08 is lower than M1's score of 9.26, even though M1 has zero prediction error.

---

# 5. Problem D — Price of Drift

## 5.1 Concept

This problem studies a quadratic loss function that balances a linear improvement term against a quadratic drift penalty.

The objective is:

\[
\boxed{L(t)=-rt+\beta t^2}
\]

Where:

- \(t\) = Decision variable.
- \(r\) = Positive improvement rate.
- \(\beta\) = Positive drift-penalty coefficient.

Assume:

\[
\beta>0
\]

## 5.2 Find the optimal value of t

Given:

\[
L(t)=-rt+\beta t^2
\]

Differentiate with respect to \(t\):

\[
\frac{dL}{dt}=-r+2\beta t
\]

At the stationary point:

\[
-r+2\beta t=0
\]

Rearranging:

\[
2\beta t=r
\]

Therefore:

\[
\boxed{t^\*=\frac{r}{2\beta}}
\]

## 5.3 Verify that the stationary point is a minimum

Differentiate again:

\[
\frac{d^2L}{dt^2}=2\beta
\]

Since:

\[
\beta>0
\]

we have:

\[
\frac{d^2L}{dt^2}>0
\]

Therefore, the stationary point is a minimum.

## 5.4 Calculate the minimum loss

Substitute:

\[
t^\*=\frac{r}{2\beta}
\]

into:

\[
L(t)=-rt+\beta t^2
\]

Then:

\[
L(t^\*)=-r\left(\frac{r}{2\beta}\right)
+\beta\left(\frac{r}{2\beta}\right)^2
\]

Simplifying:

\[
=-\frac{r^2}{2\beta}
+\frac{r^2}{4\beta}
\]

Therefore:

\[
\boxed{L(t^\*)=-\frac{r^2}{4\beta}}
\]

## 5.5 Derive the guarantee condition

Suppose:

\[
r\leq r_{\max}
\]

and the requirement is:

\[
t^\*\leq T
\]

Using:

\[
t^\*=\frac{r}{2\beta}
\]

we obtain:

\[
\frac{r}{2\beta}\leq T
\]

For the guarantee to hold for all \(r\leq r_{\max}\):

\[
\frac{r_{\max}}{2\beta}\leq T
\]

Rearranging for positive \(T\) and \(\beta\):

\[
\boxed{\beta\geq\frac{r_{\max}}{2T}}
\]

This is the required lower bound on the drift-penalty coefficient.

## 5.6 Loss Curves Graph

![Problem D — Loss Curves](Calculations/Problem-D-Graphs/01_loss_curves.png)

*Figure D1. Quadratic loss curves illustrating how the parameters affect the loss function.*

## 5.7 Optimal t Graph

![Problem D — Optimal t](Calculations/Problem-D-Graphs/02_optimal_t.png)

*Figure D2. Variation of the optimal decision variable under different parameter settings.*

## 5.8 Minimum Loss Graph

![Problem D — Minimum Loss](Calculations/Problem-D-Graphs/03_minimum_loss.png)

*Figure D3. Variation of the minimum achievable loss.*

## 5.9 Guarantee Condition Graph

![Problem D — Guarantee Condition](Calculations/Problem-D-Graphs/04_guarantee_condition.png)

*Figure D4. Illustration of the coefficient constraint required to guarantee the upper bound on t.*

## 5.10 Optimal t Sensitivity Graph

![Problem D — Optimal t Sensitivity](Calculations/Graphs/Problem-D-Optimal-t-Sensitivity.png)

*Figure D5. Sensitivity of the optimal decision variable to changes in model parameters.*

## 5.11 Important observations

- Increasing \(r\) increases the optimal \(t^\*\).
- Increasing \(\beta\) decreases the optimal \(t^\*\).
- Positive \(\beta\) makes the quadratic objective convex.
- The guarantee condition provides a lower bound on \(\beta\).

## 5.12 Final results

\[
\boxed{t^\*=\frac{r}{2\beta}}
\]

\[
\boxed{L(t^\*)=-\frac{r^2}{4\beta}}
\]

\[
\boxed{\beta\geq\frac{r_{\max}}{2T}}
\]

---

# 6. Problem E — LLMs in Farming

## 6.1 Concept

Large Language Models (LLMs) can help farmers access agricultural information, understand common problems and receive decision-support information in local languages.

However, these systems must be used responsibly because incorrect agricultural advice can cause financial or environmental harm.

## 6.2 Opportunities

1. **Local-language assistance:** Provide agricultural information in languages familiar to farmers.
2. **Crop information:** Explain crop practices and answer common questions.
3. **Irrigation support:** Help farmers understand water-management information.
4. **Pest information:** Explain possible symptoms and suggest when expert help is required.
5. **Knowledge access:** Make agricultural information easier to search and understand.

## 6.3 Risks

1. **Hallucination:** The model may generate incorrect information confidently.
2. **Local-context mismatch:** Advice may not suit the farmer's location, soil, climate or crop.
3. **Connectivity limitations:** Some farmers may have unreliable internet access.
4. **Language limitations:** Translation may be incomplete or misleading.
5. **Unsafe recommendations:** Incorrect pesticide or chemical guidance may cause harm.

## 6.4 Farming AI Opportunities and Risks Diagram

![Problem E — Farming AI Opportunities and Risks](Calculations/Graphs/Problem-E-Farming-AI-Opportunities-Risks.png)

*Figure E1. Potential benefits and risks of applying language models in agriculture.*

## 6.5 Responsible Farming AI Workflow

![Problem E — Farming AI Workflow](Calculations/Graphs/Problem-E-Farming-AI-Workflow.png)

*Figure E2. A responsible workflow from farmer query to contextual information and verification.*

## 6.6 Safeguards

- Use verified agricultural sources.
- Ask for relevant local context before giving recommendations.
- Clearly communicate uncertainty.
- Refer high-risk decisions to qualified agricultural experts.
- Never invent pesticide dosages or claim unverified safety.
- Support local languages and low-connectivity environments.
- Protect farmers' personal and farm data.

## 6.7 Conclusion

LLMs can improve access to agricultural information, but they should act as decision-support tools rather than replacements for qualified agricultural experts.

---

# 7. Complete Visual Gallery

## 7.1 Combined Visual Gallery

![Complete IMLC Visual Gallery](Calculations/IMLC-All-Visuals-Gallery.png)

*Figure G1. Combined overview of the individual problem diagrams and graphs.*

## 7.2 Additional Graph Gallery

![Additional IMLC Graph Gallery](Calculations/IMLC-All-Graphs-Gallery.png)

*Figure G2. Additional overview of the generated graphs.*

## 7.3 Individual Visual Inventory

| Problem | Diagram or Graph | File |
|---|---|---|
| A | Machine Learning Lifecycle | `Problem-A-ML-Lifecycle.png` |
| A | Feedback and Retraining Loop | `Problem-A-Feedback-Retraining-Loop.png` |
| B | Greenhouse Decision Tree | `Problem-B-Greenhouse-Decision-Tree.png` |
| B | Sensor Decision Flow | `Problem-B-Sensor-Decision-Flow.png` |
| C | Prediction Comparison | `Problem-C-Prediction-Comparison.png` |
| C | Residual Error Plot | `Problem-C-Residual-Error-Plot.png` |
| C | Regularized Score | `Problem-C-Regularized-Score.png` |
| D | Loss Curves | `01_loss_curves.png` |
| D | Optimal t | `02_optimal_t.png` |
| D | Minimum Loss | `03_minimum_loss.png` |
| D | Guarantee Condition | `04_guarantee_condition.png` |
| D | Optimal t Sensitivity | `Problem-D-Optimal-t-Sensitivity.png` |
| E | Farming AI Opportunities and Risks | `Problem-E-Farming-AI-Opportunities-Risks.png` |
| E | Farming AI Workflow | `Problem-E-Farming-AI-Workflow.png` |

**Total: 14 individual visuals**, plus two combined gallery images.

---

# 8. Project Structure

```text
IMLC-2026/
│
├── README.md
├── app.py
├── requirements.txt
│
├── .streamlit/
│   └── config.toml
│
├── Calculations/
│   │
│   ├── Graphs/
│   │   ├── Problem-A-Feedback-Retraining-Loop.png
│   │   ├── Problem-A-ML-Lifecycle.png
│   │   ├── Problem-B-Greenhouse-Decision-Tree.png
│   │   ├── Problem-B-Sensor-Decision-Flow.png
│   │   ├── Problem-C-Prediction-Comparison.png
│   │   ├── Problem-C-Regularized-Score.png
│   │   ├── Problem-C-Residual-Error-Plot.png
│   │   ├── Problem-D-Optimal-t-Sensitivity.png
│   │   ├── Problem-E-Farming-AI-Opportunities-Risks.png
│   │   └── Problem-E-Farming-AI-Workflow.png
│   │
│   ├── Problem-D-Graphs/
│   │   ├── 01_loss_curves.png
│   │   ├── 02_optimal_t.png
│   │   ├── 03_minimum_loss.png
│   │   └── 04_guarantee_condition.png
│   │
│   ├── IMLC-All-Graphs-Gallery.png
│   ├── IMLC-All-Visuals-Gallery.png
│   ├── build_all_visuals_gallery.py
│   ├── create_gallery.py
│   ├── generate_additional_graphs.py
│   ├── problem_a_diagram.py
│   ├── problem_b_diagram.py
│   ├── problem_c.py
│   ├── problem_c_graphs.py
│   ├── problem_d.py
│   ├── problem_e_diagram.py
│   └── verify_environment.py
│
└── Documentation/
    └── IMLC-2026-Worked-Study-Notes.md
```

---

# 9. Python Scripts and Graph Generation

The project uses Python scripts to generate the diagrams and graphs.

Activate the virtual environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

Generate the problem visuals:

```powershell
python .\Calculations\problem_a_diagram.py
python .\Calculations\problem_b_diagram.py
python .\Calculations\problem_c.py
python .\Calculations\problem_c_graphs.py
python .\Calculations\problem_d.py
python .\Calculations\problem_e_diagram.py
```

Generate the combined visual gallery:

```powershell
python .\Calculations\build_all_visuals_gallery.py
```

Run the interactive Streamlit study application locally:

```powershell
python -m streamlit run .\app.py
```

After generation, verify that the expected image files exist and are non-empty.

---

# 10. Study and Verification Notes

- This repository is a personal learning and preparation workspace.
- The worked explanations and graphs are study aids, not an official answer key.
- Verify all calculations, assumptions, boundary conditions and interpretations.
- Understand the reasoning and prepare your own competition responses.
- Follow the official submission rules and file requirements.

**Official submission information:**

https://imlco.org/en/submission

---

**End of IMLC 2026 Qualification Round Study Guide.**
