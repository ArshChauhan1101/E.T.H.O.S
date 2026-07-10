# 🌌 Project E.T.H.O.S.
### Extraterrestrial Target Habitability Observation System

Project E.T.H.O.S. is an automated machine learning pipeline designed to transform raw space data into validated, potentially habitable worlds. This system addresses the "noise" bottleneck in astronomical data by utilizing AI to distinguish genuine exoplanetary candidates from telescope glitches and stellar anomalies.

---

## 🎯 Project Motivation
Space telescopes like Kepler capture thousands of signals, but many are "False Positives" caused by binary stars, sunspots, or instrument errors. Manually verifying these is a nearly impossible and time-consuming task for astrobiologists.

**The Goal:** Create an automated, lightning-fast discovery engine that quickly filters out counterfeit signals to evaluate authentic planetary bodies.

---

## 🧠 Algorithm Profile

At the core of E.T.H.O.S. is a robust **Random Forest Classifier**.

### Why Random Forest?
The Random Forest algorithm is an ensemble learning method constructed from numerous decision trees. We selected this algorithm because:
1. **High Dimensionality Handling**: Kepler transit data comprises multifaceted variables (radius, insolation flux, transit dynamics). Random forests manage complex, high-dimensional datasets exceptionally well.
2. **Non-linear Relationship Mapping**: Cosmic physics does not follow linear regression lines. Random forest effortlessly models the non-linear intricacies between planetary traits.
3. **Resilience to Overfitting**: By aggregating the outputs of hundreds of distinct decision trees, the model eliminates the severe overfitting dangers common in deep learning architectures trained on limited planetary constraints.

The system evaluates **25 distinct Kepler Object of Interest (KOI) parameters** (such as Orbital Period, Impact Parameter, Transit Depth, and Equilibrium Temperature) and guarantees a highly reliable binary output: `CONFIRMED` (1) or `FALSE POSITIVE` (0).

---

## ✨ Features
*   **Dual-Interface Discovery Engine**:
    *   **Single Signal Analysis**: Manually input a star system's data points via the interactive web portal for instantaneous validation.
    *   **Bulk CSV Processing**: Upload raw Kepler batches and evaluate thousands of planets simultaneously in seconds.
*   **RESTful Machine Learning API**: A blisteringly fast FastAPI backend housing the Random Forest Model stored cleanly in memory structure.
*   **Immersive Web Dashboard**: A custom Streamlit frontend adorned with an animated, star-studded space aesthetic built using intricate CSS and HTML canvas overlays.

---

## 🛠️ Tech Stack & Architecture

*   **Machine Learning**: `scikit-learn` (Random Forest Classifier), `joblib`, `pandas`
*   **Backend System**: `FastAPI`, `Pydantic`, Python 3.13
*   **Frontend UI**: `Streamlit`
*   **Deployment Operations**: `Docker` and `Docker Compose`

---

## 🚀 Getting Started

The most reliable way to execute Project E.T.H.O.S. is via its containerized architecture.

### Prerequisites
*   [Docker Desktop](https://www.docker.com/products/docker-desktop/) installed and running.
*   Git

### Deployment Instructions

1.  **Clone the Repository**
    ```bash
    git clone https://github.com/ArshChauhan1101/E.T.H.O.S.git
    cd ETHOS-MLPROJECT-main
    ```

2.  **Launch via Docker Compose**
    ```bash
    docker-compose up --build
    ```

3.  **Access the System**
    *   **Discovery Engine Dashboard (Frontend)**: [http://localhost:8501](http://localhost:8501)
    *   **Backend API Documentation (Swagger UI)**: [http://localhost:8000/docs](http://localhost:8000/docs)

### Manual Local Execution (Without Docker)

If you prefer a bare-metal execution:

**Backend Setup:**
```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

**Frontend Setup (New Terminal Window):**
```bash
cd frontendcode
pip install -r requirements.txt
export API_BASE="http://localhost:8000"
streamlit run main.py
```

---

## 👨‍🚀 Team Members (Group 9)
*   Arsh Chauhan
*   Girish Bhuteja
*   Tanishk Sharma
*   Ansh Arora
