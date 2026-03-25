import streamlit as st
import pandas as pd
import numpy as np
import time

# --- Page Configuration ---
st.set_page_config(page_title="Project E.T.H.O.S.", page_icon="🚀", layout="wide")

# Custom CSS for a "Space" feel - FIXED keyword argument here
st.markdown("""
    <style>
    .main { background-color: #0e1117; color: white; }
    .stButton>button { width: 100%; border-radius: 5px; height: 3em; background-color: #4CAF50; color: white; }
    </style>
    """, unsafe_allow_html=True)

# --- Sidebar ---
with st.sidebar:
    st.title("🛰️ E.T.H.O.S.")
    st.subheader("Extraterrestrial Target Habitability Observation System")
    st.divider()
    
    # Model Selection Strategy
    st.write("**Model Strategy**")
    model_choice = st.radio("Select Processing Engine:", ["Random Forest", "Neural Network (MLP)"])
    
    st.divider()
    st.info("Group 9: Arsh, Girish, Tanishk, Ansh")

# --- Main UI ---
st.title("🌌 Extraterrestrial Target Habitability Observation System")
st.write("Automatically filter Kepler signals and rank Earth-like candidates.")

# 1. Data Input
uploaded_file = st.file_uploader("Upload Kepler cumulative dataset (CSV)", type="csv")

if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.success(f"Loaded {len(df)} telescope signals.")
    
    # Preview
    with st.expander("Preview Raw Satellite Data"):
        st.dataframe(df.head(10))

    # 2. Execution
    if st.button("✨ START AUTOMATED ANALYSIS"):
        
        # --- PHASE 1: DISCOVERY CLASSIFIER ---
        st.header("Phase 1: Discovery Classifier")
        progress_bar = st.progress(0)
        
        with st.spinner('Filtering noise and telescope glitches...'):
            time.sleep(1.5) # Simulating processing
            # Logic: Separate Confirmed from False Positives
            # In your real code, you'd call: model1.predict(df)
            df['Status'] = np.random.choice(['CONFIRMED', 'FALSE POSITIVE'], size=len(df), p=[0.3, 0.7])
            confirmed_df = df[df['Status'] == 'CONFIRMED'].copy()
            progress_bar.progress(50)

        # Metrics for Phase 1
        col1, col2, col3 = st.columns(3)
        col1.metric("Total Signals", len(df))
        col2.metric("Confirmed Planets", len(confirmed_df))
        col3.metric("False Positives Filtered", len(df) - len(confirmed_df))

        # --- PHASE 2: HABITABILITY ASSESSOR ---
        st.header("Phase 2: Habitability Assessment")
        
        if not confirmed_df.empty:
            with st.spinner('Calculating Earth Similarity Index (ESI)...'):
                time.sleep(2) # Simulating ML inference
                # Logic: Predict ESI for confirmed planets
                # In your real code: model2.predict(confirmed_df)
                confirmed_df['ESI_Score'] = np.random.uniform(0.0, 1.0, size=len(confirmed_df))
                
                # Sorting by most habitable
                results = confirmed_df[['Status', 'ESI_Score']].sort_values(by='ESI_Score', ascending=False)
                progress_bar.progress(100)

            # Display Results
            st.subheader("Top Ranked Worlds")
            
            # Styling the dataframe to highlight high ESI
            def color_esi(val):
                color = '#2ecc71' if val > 0.8 else '#f1c40f' if val > 0.5 else '#e74c3c'
                return f'color: {color}'

            st.table(results.head(10).style.applymap(color_esi, subset=['ESI_Score']))
            
            # Download button for the results
            csv = results.to_csv(index=False).encode('utf-8')
            st.download_button("📥 Download Habitability Report", data=csv, file_name="ethos_results.csv", mime="text/csv")
        else:
            st.error("No real planets detected in this batch of data.")

else:
    # Placeholder when no file is uploaded
    st.warning("Awaiting telescope data upload...")
    st.image("https://images.unsplash.com/photo-1446776811953-b23d57bd21aa?auto=format&fit=crop&q=80&w=1000", caption="Deep Space Observation in progress")