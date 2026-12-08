from pathlib import Path
import streamlit as st

ROOT = Path(__file__).resolve().parent
CALCULATIONS = ROOT / "Calculations"
NOTES = ROOT / "Documentation" / "IMLC-2026-Worked-Study-Notes.md"

st.set_page_config(
    page_title="IMLC 2026 | Interactive Study Studio",
    page_icon="📘",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.title("📘 IMLC 2026 — Interactive Study Studio")
st.caption("Qualification Round learning dashboard | Problems A–E | Worked study notes | Visual explorer")

images = sorted(CALCULATIONS.rglob("*.png")) if CALCULATIONS.exists() else []
image_names = [str(p.relative_to(ROOT)).replace("\\", "/") for p in images]

with st.sidebar:
    st.title("Study navigation")
    page = st.radio(
        "Choose a section",
        [
            "Overview",
            "Problem A — ML lifecycle",
            "Problem B — Greenhouse decision tree",
            "Problem C — Model fitting",
            "Problem D — Optimization",
            "Problem E — Farming LLMs",
            "Formula library",
            "All graphs and images",
            "Study notes and findings",
            "Knowledge check",
        ],
    )
    st.divider()
    st.metric("Problems", "5")
    st.metric("PNG images found", len(images))
    st.caption("Images are loaded from the existing Calculations folders.")

PROBLEMS = {
    "A": {
        "title": "Machine Learning Lifecycle",
        "summary": "A machine-learning system moves from data collection through preparation, training, evaluation, deployment, inference, monitoring and feedback.",
        "steps": [
            ("Data collection", "Gather relevant, representative and permitted data."),
            ("Data preparation", "Clean, label, validate and split the data."),
            ("Model training", "Fit model parameters using training data."),
            ("Evaluation", "Measure performance on data not used for fitting."),
            ("Deployment", "Make the evaluated model available in an application."),
            ("Inference", "Use the deployed model to produce predictions."),
            ("Monitoring", "Track performance, drift, errors and operational behaviour."),
            ("Feedback and retraining", "Use reviewed feedback and suitable new data to improve a future model."),
        ],
        "takeaway": "Deployment is not the end of the lifecycle. Monitoring and feedback can lead to another training and evaluation cycle.",
    },
    "B": {
        "title": "Greenhouse Decision Tree",
        "summary": "A rule-based controller makes a decision from sensor readings. The original temperature and humidity rules must be distinguished from any illustrative extension.",
        "rules": [
            "If temperature > 28°C: OPEN.",
            "Otherwise, if humidity > 70%: OPEN.",
            "Otherwise: KEEP CLOSED.",
        ],
        "takeaway": "The CO₂ threshold of 1250 ppm shown in some extended study material is an illustrative addition, not a verified original-paper rule or a validated greenhouse safety standard.",
    },
    "C": {
        "title": "Model Fitting and Regularization",
        "summary": "Compare two candidate models using the specified objective J(M) = SSE(M) + P(M).",
        "models": [
            ("M1", "0.2x³ − 0.9x² + 2.9x + 1", "0", "9.26", "9.26"),
            ("M2", "2x + 1", "0.08", "4", "4.08"),
        ],
        "takeaway": "Under the stated objective, M2 has the smaller score: 4.08 < 9.26. This conclusion follows from the specified penalty convention.",
    },
    "D": {
        "title": "Mathematical Optimization",
        "summary": "Minimize the loss L(t) = −rt + βt², where β > 0.",
        "derivation": [
            ("Loss function", "L(t) = −rt + βt²"),
            ("First derivative", "dL/dt = −r + 2βt"),
            ("Stationary point", "−r + 2βt = 0"),
            ("Optimal value", "t* = r/(2β)"),
            ("Second derivative", "d²L/dt² = 2β > 0"),
            ("Minimum loss", "L(t*) = −r²/(4β)"),
            ("Guarantee condition", "For r ≤ r_max and t* ≤ T, with β,T > 0: β ≥ r_max/(2T)."),
        ],
        "takeaway": "The positive second derivative proves the stationary point is a minimum. The guarantee condition assumes the stated positive parameters and bound on r.",
    },
    "E": {
        "title": "Large Language Models in Farming",
        "summary": "LLMs can make agricultural information easier to access, but their outputs need grounding, local context and human oversight.",
        "opportunities": [
            "Local-language access to agricultural information.",
            "Explanations of crop, irrigation and pest-management concepts.",
            "Question answering and decision-support workflows.",
            "Summaries of verified agricultural guidance.",
        ],
        "risks": [
            "Hallucinated or outdated recommendations.",
            "Advice that does not fit local crops, soil, climate or conditions.",
            "Connectivity, language and digital-literacy barriers.",
            "Privacy risks when farmers share personal or farm data.",
            "Unsafe or unsupported chemical-use recommendations.",
        ],
        "safeguards": [
            "Ground answers in trusted, current agricultural sources.",
            "Ask for relevant local context and identify missing information.",
            "Communicate uncertainty and limitations.",
            "Refer high-risk decisions to qualified agricultural experts.",
            "Never invent pesticide dosages or claim unverified safety.",
        ],
        "takeaway": "Use an LLM as an information assistant, not as an unquestioned replacement for local expertise.",
    },
}

def show_image(path, caption=None, width="stretch"):
    try:
        st.image(str(path), caption=caption or path.name, width=width)
    except Exception as exc:
        st.error(f"Could not display {path.name}: {exc}")

def show_problem_images(letter):
    selected = [p for p in images if p.name.lower().startswith(f"problem-{letter.lower()}-")]
    if selected:
        st.subheader("Related diagrams and graphs")
        for path in selected:
            show_image(path, path.name)
    else:
        st.info("No image filename matched this problem prefix. See the complete image explorer.")

def show_notes():
    if NOTES.exists():
        st.markdown(NOTES.read_text(encoding="utf-8"))
    else:
        st.warning("The worked study notes file was not found.")

if page == "Overview":
    st.header("Dashboard overview")
    c1, c2, c3 = st.columns(3)
    c1.metric("Problems", "A–E")
    c2.metric("Images discovered", len(images))
    c3.metric("Study notes", "Available" if NOTES.exists() else "Missing")
    st.markdown("""
    This workspace brings together the available IMLC qualification-round study material:
    - Problem explanations and worked calculations.
    - Formula derivations and mathematical reasoning.
    - Graphs and diagrams stored in `Calculations`.
    - Original worked notes from `Documentation`.
    - Knowledge checks for revision.
    """)
    st.info("Use the sidebar to open each problem, browse every image, or review the study notes.")
    st.subheader("Problem map")
    for key, item in PROBLEMS.items():
        st.markdown(f"**Problem {key} — {item['title']}**")
        st.write(item["summary"])

elif page.startswith("Problem A"):
    p = PROBLEMS["A"]
    st.header("Problem A — " + p["title"])
    st.write(p["summary"])
    for i, (heading, description) in enumerate(p["steps"], 1):
        st.markdown(f"**{i}. {heading}**")
        st.write(description)
    st.success(p["takeaway"])
    show_problem_images("A")

elif page.startswith("Problem B"):
    p = PROBLEMS["B"]
    st.header("Problem B — " + p["title"])
    st.write(p["summary"])
    st.subheader("Decision rules")
    for rule in p["rules"]:
        st.markdown(f"- {rule}")
    st.subheader("Try the rule-based controller")
    temperature = st.number_input("Temperature (°C)", value=27.0, step=0.5)
    humidity = st.number_input("Humidity (%)", value=65.0, step=1.0)
    if temperature > 28:
        decision = "OPEN"
        reason = "Temperature is above 28°C."
    elif humidity > 70:
        decision = "OPEN"
        reason = "Temperature is not above 28°C, but humidity is above 70%."
    else:
        decision = "KEEP CLOSED"
        reason = "Neither original threshold is exceeded."
    st.metric("Rule-based decision", decision)
    st.caption(reason)
    st.warning(p["takeaway"])
    st.caption("This is a learning demonstration, not a validated real-world greenhouse controller.")
    show_problem_images("B")

elif page.startswith("Problem C"):
    p = PROBLEMS["C"]
    st.header("Problem C — " + p["title"])
    st.write(p["summary"])
    st.latex(r"J(M)=SSE(M)+P(M)")
    st.markdown("**Given observations:**")
    st.latex(r"(x,y)=(0,1),(1,3.2),(2,4.8),(3,7)")
    st.subheader("Candidate models and scores")
    for name, equation, sse, penalty, score in p["models"]:
        with st.expander(f"{name}: {equation}", expanded=True):
            st.write(f"Sum of squared errors (SSE): **{sse}**")
            st.write(f"Specified penalty P(M): **{penalty}**")
            st.write(f"Objective score J(M): **{score}**")
    st.markdown("**M1 penalty calculation**")
    st.latex(r"0.2^2+(-0.9)^2+2.9^2=9.26")
    st.markdown("**M2 residuals**")
    st.latex(r"0,\;0.2,\;-0.2,\;0")
    st.latex(r"SSE(M_2)=0^2+0.2^2+(-0.2)^2+0^2=0.08")
    st.success(p["takeaway"])
    st.caption("Use the penalty definition specified in the question; do not silently replace it with a different convention.")
    show_problem_images("C")

elif page.startswith("Problem D"):
    p = PROBLEMS["D"]
    st.header("Problem D — " + p["title"])
    st.write(p["summary"])
    for heading, equation in p["derivation"]:
        st.markdown(f"**{heading}**")
        st.latex(equation)
    st.success(p["takeaway"])
    show_problem_images("D")
    st.subheader("Explore the loss curve")
    r = st.slider("r", min_value=0.1, max_value=10.0, value=4.0, step=0.1)
    beta = st.slider("β", min_value=0.1, max_value=5.0, value=1.0, step=0.1)
    t_star = r / (2 * beta)
    minimum_loss = -(r ** 2) / (4 * beta)
    st.metric("Optimal t*", f"{t_star:.3f}")
    st.metric("Minimum loss", f"{minimum_loss:.3f}")
    st.caption("Interactive values illustrate the derived equations; they do not replace the parameters in the original question.")

elif page.startswith("Problem E"):
    p = PROBLEMS["E"]
    st.header("Problem E — " + p["title"])
    st.write(p["summary"])
    for heading, items in [
        ("Opportunities", p["opportunities"]),
        ("Risks", p["risks"]),
        ("Safeguards", p["safeguards"]),
    ]:
        st.subheader(heading)
        for item in items:
            st.markdown(f"- {item}")
    st.success(p["takeaway"])
    show_problem_images("E")

elif page == "Formula library":
    st.header("Formula library and derivations")
    formulas = [
        ("Regularized objective", r"J(M)=SSE(M)+P(M)"),
        ("Sum of squared errors", r"SSE(M)=\sum_i (y_i-\hat y_i)^2"),
        ("Problem C — M1 penalty", r"0.2^2+(-0.9)^2+2.9^2=9.26"),
        ("Problem C — M2 score", r"J(M_2)=0.08+4=4.08"),
        ("Problem D — loss", r"L(t)=-rt+\beta t^2"),
        ("First derivative", r"\frac{dL}{dt}=-r+2\beta t"),
        ("Stationary point", r"t^*=\frac{r}{2\beta}"),
        ("Second derivative", r"\frac{d^2L}{dt^2}=2\beta>0"),
        ("Minimum loss", r"L(t^*)=-\frac{r^2}{4\beta}"),
        ("Guarantee condition", r"\beta\geq\frac{r_{\max}}{2T}"),
    ]
    for label, formula in formulas:
        with st.expander(label):
            st.latex(formula)
    st.caption("The formula library summarizes the equations in the available worked study material.")

elif page == "All graphs and images":
    st.header("Complete image and graph explorer")
    st.write(f"Found **{len(images)} PNG files** recursively under `Calculations`.")
    if not images:
        st.warning("No PNG files found.")
    else:
        names = [str(p.relative_to(ROOT)).replace("\\", "/") for p in images]
        selected = st.selectbox("Select an image", names, index=0)
        selected_path = ROOT / selected
        index = names.index(selected)
        col1, col2, col3 = st.columns([1, 2, 1])
        with col1:
            if st.button("← Previous", disabled=index == 0, use_container_width=True):
                st.session_state.image_choice = names[index - 1]
                st.rerun()
        with col3:
            if st.button("Next →", disabled=index == len(names) - 1, use_container_width=True):
                st.session_state.image_choice = names[index + 1]
                st.rerun()
        if "image_choice" in st.session_state and st.session_state.image_choice in names:
            selected = st.session_state.image_choice
            selected_path = ROOT / selected
            index = names.index(selected)
        st.caption(f"Image {index + 1} of {len(images)}")
        show_image(selected_path, selected)
        st.divider()
        st.subheader("All images")
        cols = st.columns(2)
        for i, path in enumerate(images):
            with cols[i % 2]:
                show_image(path, str(path.relative_to(ROOT)).replace("\\", "/"))

elif page == "Study notes and findings":
    st.header("Worked study notes and findings")
    st.caption("The original notes file is displayed below without modifying it.")
    show_notes()
    st.divider()
    st.subheader("Important interpretation notes")
    st.markdown("""
    - Problem B's CO₂ threshold is an illustrative extension unless confirmed by the original question.
    - Problem C uses the penalty convention specified in the problem.
    - Problem D's guarantee assumes positive β and T and the stated upper bound on r.
    - Problem E recommendations should be grounded in trusted agricultural sources.
    """)
    st.info("Check every statement and worked step against the original competition paper before relying on it.")

elif page == "Knowledge check":
    st.header("Knowledge check")
    questions = [
        ("A", "Which stage checks model performance on data not used for fitting?", ["Training", "Evaluation", "Deployment"], "Evaluation"),
        ("B", "Under the original rules, when is the greenhouse opened?", ["Temperature > 28°C or humidity > 70% after the temperature check", "Always", "Only when both are below threshold"], "Temperature > 28°C or humidity > 70% after the temperature check"),
        ("C", "Which candidate has the lower specified objective score?", ["M1", "M2"], "M2"),
        ("D", "What is the stationary point of L(t) = −rt + βt²?", ["r/(2β)", "2β/r", "−rβ"], "r/(2β)"),
        ("E", "What is an important safeguard for farming LLMs?", ["Invent missing dosages", "Ground answers in trusted sources", "Ignore local context"], "Ground answers in trusted sources"),
    ]
    score = 0
    answers = {}
    for key, question, options, correct in questions:
        answers[key] = st.radio(f"Problem {key}: {question}", options, key=f"quiz_{key}")
    if st.button("Check my answers", type="primary"):
        for key, question, options, correct in questions:
            if answers[key] == correct:
                score += 1
                st.success(f"Problem {key}: Correct")
            else:
                st.error(f"Problem {key}: Review the relevant problem section.")
        st.metric("Your revision score", f"{score} / {len(questions)}")

st.divider()
st.caption("Independent study resource. Not an official IMLC answer key or certificate. Verify the original question wording and your own work.")
