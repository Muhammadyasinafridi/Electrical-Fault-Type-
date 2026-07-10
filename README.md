# ⚡ Electrical Fault Type Predictor

A web-based Machine Learning application that analyzes three-phase power system telemetry parameters (Currents and Voltages) to diagnose and classify electrical grid faults in real time.

## 🔗 Live Application UI/UX
👉 **[Click Here to Test the Live App Layout]https://electrical-fault-type-predictor.onrender.com
Note: The live link is hosted on a free tier cloud server. If it hasn't been opened recently, please give it 30–60 seconds to wake up on the first load!

---

## 📌 Project Overview
In electrical power distribution systems, faults (short circuits) must be detected and isolated rapidly to prevent equipment damage and grid failure. This project implements a **Decision Tree Classifier** that processes live three-phase telemetry to instantly identify system stability states.

### Classifiable Fault Conditions:
* **No Fault** ✅ (Normal System Balance)
* **Line-to-Ground Fault (LG)** ⚠️ (Single-phase isolation failure)
* **Line-to-Line Fault (LL)** ⚠️ (Phase-to-phase short circuit)
* **Double Line-to-Ground Fault (LLG)** ⚠️ (Two phases shorted to earth)

---

## 📐 Automated Feature Engineering
The Python backend automatically calculates line-to-line differentials and zero-sequence components from raw telemetry inputs using standard symmetrical and differential calculations:

* **Line Voltages:** $V_{ab} = V_a - V_b$, $V_{bc} = V_b - V_c$, $V_{ca} = V_c - V_a$
* **Line Currents:** $I_{ab} = I_a - I_b$, $I_{bc} = I_b - I_c$, $I_{ca} = I_c - I_a$
* **Zero-Sequence Current Residual:** $I_0 = I_a + I_b + I_c$

---

## 📁 Repository Structure
```text
├── templates/
│   └── index.html      # Frontend UI Dashboard layout
├── app.py              # Flask/Gradio App backend routing & model inference
├── decision_tree_fault_model.pkl  # Serialized Trained Machine Learning Model
├── requirements.txt    # Application dependency management manifest
└── README.md           # Project documentation
