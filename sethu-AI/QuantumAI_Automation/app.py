
import streamlit as st

st.set_page_config(
    page_title="QuantumAI Automation",
    page_icon="⚛️",
    layout="wide"
)

st.title("⚛️ QuantumAI Automation")
st.subheader("AI vs Quantum Computing Across Criticality Levels")

st.write(
    "Explore how Artificial Intelligence and Quantum Computing "
    "can contribute to automating tasks with different levels of criticality."
)

criticality_data = {
    "Low Criticality": [
        ("Task automation", "AI automates emails and reminders.", "Quantum computing is unnecessary for most such tasks."),
        ("Data processing", "AI classifies and organizes information.", "Quantum algorithms may offer specialized approaches, but are not practical here."),
        ("Recommendations", "AI recommends movies and products.", "Quantum recommendation methods remain experimental."),
        ("Personal assistance", "AI supports chatbots and virtual assistants.", "Quantum computing does not replace ordinary assistant systems."),
        ("Feasibility", "AI is widely available and practical.", "AI is the suitable current technology.")
    ],

    "Medium Criticality": [
        ("E-commerce", "AI supports product recommendations and inventory forecasting.", "Quantum optimization may help explore complex logistics problems in the future."),
        ("Banking", "AI detects suspicious transaction patterns.", "Quantum methods may support specialized financial optimization."),
        ("Transport", "AI predicts traffic and helps plan routes.", "Quantum optimization is being researched for routing problems."),
        ("Manufacturing", "AI predicts equipment failures.", "Quantum simulation may help investigate materials and processes."),
        ("Feasibility", "AI is commercially used today.", "Quantum applications are mostly experimental and problem-specific.")
    ],

    "High Criticality": [
        ("Healthcare", "AI assists medical image analysis and clinical workflows.", "Quantum methods may eventually support molecular simulation research."),
        ("Cybersecurity", "AI helps identify unusual security activity.", "Quantum computing creates both potential cryptographic risks and research opportunities."),
        ("Aviation", "AI assists monitoring and maintenance.", "Quantum optimization research may support complex scheduling."),
        ("Critical decisions", "AI requires human oversight and careful validation.", "Quantum computing is not a substitute for verified safety-critical decision systems."),
        ("Feasibility", "AI can support carefully supervised workflows.", "Quantum computing is not currently ready for general high-criticality automation.")
    ]
}

level = st.selectbox(
    "Select Criticality Level",
    list(criticality_data.keys())
)

st.header(f"{level}: AI vs Quantum Computing")

for index, item in enumerate(criticality_data[level], start=1):
    topic, ai, quantum = item

    with st.expander(f"{index}. {topic}", expanded=True):
        col1, col2 = st.columns(2)

        with col1:
            st.markdown("### 🤖 Artificial Intelligence")
            st.write(ai)

        with col2:
            st.markdown("### ⚛️ Quantum Computing")
            st.write(quantum)

st.divider()

st.header("Advantages and Limitations")

col1, col2 = st.columns(2)

with col1:
    st.subheader("AI")
    st.success(
        """
        Advantages:
        - Widely available
        - Practical applications
        - Fast data processing
        - Easier integration
        - Scalable solutions
        """
    )

    st.error(
        """
        Limitations:
        - Biased training data
        - Incorrect predictions
        - Privacy concerns
        - Security vulnerabilities
        - Human oversight required
        """
    )

with col2:
    st.subheader("Quantum Computing")
    st.success(
        """
        Potential advantages:
        - Specialized optimization
        - Quantum system simulation
        - New computational approaches
        - Research opportunities
        - Potential future breakthroughs
        """
    )

    st.error(
        """
        Current limitations:
        - Experimental hardware
        - High implementation cost
        - Error correction challenges
        - Limited practical applications
        - Not suitable for every problem
        """
    )

st.divider()

st.header("Risk and Mitigation")

st.markdown("""
| Risk | Mitigation |
|---|---|
| AI incorrect outputs | Human verification |
| Data privacy | Secure data handling |
| AI bias | Fairness testing |
| Quantum hardware errors | Error correction research |
| Overdependence on automation | Human supervision |
""")

st.divider()

st.header("Quantum Circuit Concept Demonstration")

st.write(
    "This is a conceptual illustration of a simple quantum bit (qubit), "
    "not a real quantum hardware execution."
)

if "quantum_demo" not in st.session_state:
    st.session_state.quantum_demo = False

if st.button("Demonstrate Qubit Concept"):
    st.session_state.quantum_demo = not st.session_state.quantum_demo

if st.session_state.quantum_demo:
    st.success("Concept: A qubit can exist in a superposition of |0⟩ and |1⟩.")
    st.code("Input: |0⟩  →  Hadamard gate  →  Superposition state")

else:
    st.info("Click the button to view the conceptual demonstration.")

st.divider()

st.header("Conclusion")

st.write(
    "AI is currently more practical for automating low, medium and "
    "many carefully supervised high-criticality workflows. Quantum "
    "computing has promising specialized research applications, but "
    "it is not a general replacement for AI or classical computers."
)

st.caption("QuantumAI | Educational Automation Comparison")
