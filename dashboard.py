import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import numpy as np

# --- Page Configuration ---
st.set_page_config(page_title="Pizza Station Six Sigma Dashboard", layout="wide")

st.title("🍕 Pizza Station Six Sigma Project: DMAIC Dashboard")
st.markdown("**Project Lead:** Kate Fox | **Sponsor:** Tom Smith | **Focus:** Friday Night Rush Efficiency")

# --- Tabs for DMAIC Phases ---
tab1, tab2, tab3, tab4 = st.tabs(["📊 Analyze (Defects)", "📏 Measure (Capability)", "⏱️ Process Flow", "💰 Financial Impact"])

# --- TAB 1: ANALYZE PHASE (Pareto & Root Cause) ---
with tab1:
    st.header("Analyze Phase: Defect Analysis")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("The 'Vital Few' Pareto Chart")
        # Data from file
        pareto_data = pd.DataFrame({
            'Category': ['Out of Range Address', 'Forgot to Record Time', 'Other Errors'],
            'Frequency': [180, 168, 32]
        })
        pareto_data = pareto_data.sort_values('Frequency', ascending=False)
        pareto_data['Cumulative Percentage'] = pareto_data['Frequency'].cumsum() / pareto_data['Frequency'].sum() * 100

        # Create Combo Chart
        fig_pareto = go.Figure()
        # Bar Chart
        fig_pareto.add_trace(go.Bar(
            x=pareto_data['Category'], 
            y=pareto_data['Frequency'], 
            name='Frequency', 
            marker_color='#1f77b4'
        ))
        # Line Chart
        fig_pareto.add_trace(go.Scatter(
            x=pareto_data['Category'], 
            y=pareto_data['Cumulative Percentage'], 
            name='Cumulative %', 
            yaxis='y2', 
            mode='lines+markers', 
            marker_color='#d62728'
        ))
        
        fig_pareto.update_layout(
            yaxis=dict(title='Frequency'),
            yaxis2=dict(title='Cumulative Percentage', overlaying='y', side='right', range=[0, 110]),
            showlegend=True,
            title="Order Defects: 78.2% of issues from top 2 sources"
        )
        st.plotly_chart(fig_pareto, use_container_width=True)
        st.caption("Validates the need for POS GPS integration and Dispatcher role.")

    with col2:
        st.subheader("Ishikawa (Fishbone) Root Causes")
        st.markdown("""
        **Head:** Late Deliveries & Inconsistent Crusts
        
        * **Man:** Lack of role clarity, Fatigue.
        * **Machine:** Oven Capacity (40/hr vs 80/hr demand).
        * **Method:** Excessive Motion (3 min walk/pizza), Manual Labeling.
        * **Material:** Cold dough temperature.
        * **Measurement:** No address validation tool.
        """)
        st.info("Key Insight: The problem is systemic (process & layout), not just personnel.")

# --- TAB 2: MEASURE & CONTROL (Capability & Stability) ---
with tab2:
    st.header("Measure & Control Phase: Process Stability")
    
    col3, col4 = st.columns(2)
    
    with col3:
        st.subheader("Process Capability (Crust Thickness)")
        
        # Generating synthetic data to match the report's Mean=5.17 and visual description
        np.random.seed(42)
        mu, sigma = 5.17, 0.2  # Approximate sigma to fit spec
        data_hist = np.random.normal(mu, sigma, 1000)
        
        fig_hist = px.histogram(data_hist, nbins=30, title="Crust Thickness Histogram", labels={'value': 'Thickness (mm)'})
        
        # Add Spec Lines
        fig_hist.add_vline(x=4.25, line_width=3, line_dash="dash", line_color="red", annotation_text="LSL (4.25)")
        fig_hist.add_vline(x=5.75, line_width=3, line_dash="dash", line_color="red", annotation_text="USL (5.75)")
        fig_hist.add_vline(x=5.0, line_width=3, line_dash="solid", line_color="green", annotation_text="Target (5.0)")
        fig_hist.add_vline(x=5.17, line_width=3, line_dash="solid", line_color="blue", annotation_text="Mean (5.17)")
        
        st.plotly_chart(fig_hist, use_container_width=True)
        st.metric("Process Cpk", "1.199", help="Process is shifted to the right (Thick)")

    with col4:
        st.subheader("Control Charts (X-bar & R)")
        
        # Generating synthetic control chart data
        samples = np.arange(1, 31)
        # X-bar data
        x_bar_values = np.random.normal(5.17, 0.1, 30)
        # R data
        r_values = np.random.normal(0.38, 0.1, 30)
        
        # X-bar Chart
        fig_xbar = go.Figure()
        fig_xbar.add_trace(go.Scatter(x=samples, y=x_bar_values, mode='lines+markers', name='Sample Mean'))
        fig_xbar.add_hline(y=5.39, line_color='red', line_dash='dash', annotation_text='UCL 5.39')
        fig_xbar.add_hline(y=4.95, line_color='red', line_dash='dash', annotation_text='LCL 4.95')
        fig_xbar.add_hline(y=5.17, line_color='green', annotation_text='CL 5.17')
        fig_xbar.update_layout(title="X-bar Chart (Mean)", height=300, margin=dict(l=20, r=20, t=40, b=20))
        st.plotly_chart(fig_xbar, use_container_width=True)

        # R Chart
        fig_r = go.Figure()
        fig_r.add_trace(go.Scatter(x=samples, y=r_values, mode='lines+markers', name='Sample Range'))
        fig_r.add_hline(y=0.803, line_color='red', line_dash='dash', annotation_text='UCL 0.803')
        fig_r.add_hline(y=0.38, line_color='green', annotation_text='CL 0.38')
        fig_r.update_layout(title="R Chart (Range)", height=300, margin=dict(l=20, r=20, t=40, b=20))
        st.plotly_chart(fig_r, use_container_width=True)

# --- TAB 3: PROCESS FLOW (Cycle Time vs Takt) ---
with tab3:
    st.header("Analyze Phase: The 'Smoking Gun' Bottleneck")
    
    # Data
    steps = ['Assembly (Walking)', 'Baking (Oven)', 'Labeling (Manual)']
    times = [270, 90, 90] # Seconds
    takt_time = 45
    
    fig_cycle = go.Figure()
    fig_cycle.add_trace(go.Bar(
        x=steps, 
        y=times, 
        text=times,
        textposition='auto',
        marker_color=['#d62728', '#ff7f0e', '#ff7f0e'] # Red for major bottleneck
    ))
    
    # Takt Time Line
    fig_cycle.add_hline(y=takt_time, line_width=4, line_color="green", annotation_text=f"Takt Time ({takt_time}s)")
    
    fig_cycle.update_layout(
        title="Cycle Time vs. Takt Time (Bottleneck Analysis)",
        yaxis_title="Seconds",
        xaxis_title="Process Step"
    )
    
    st.plotly_chart(fig_cycle, use_container_width=True)
    st.error("Assembly takes 270s vs 45s Takt Time due to motion waste (Walking to fridge).")

# --- TAB 4: FINANCIAL IMPACT ---
with tab4:
    st.header("Conclusion: Financial Imperative")
    
    # Waterfall Chart Data
    fig_waterfall = go.Figure(go.Waterfall(
        name = "20", orientation = "v",
        measure = ["relative", "relative", "relative", "total"],
        x = ["Current Revenue", "Volume Recovery", "New Equipment Cost", "Net Future Revenue"],
        textposition = "outside",
        text = ["Baseline", "+$75k", "-$20k", "Net Gain"],
        y = [0, 75000, -20000, 55000],
        connector = {"line":{"color":"rgb(63, 63, 63)"}},
    ))

    fig_waterfall.update_layout(
        title = "Projected Financial Impact (Year 1)",
        showlegend = True
    )

    st.plotly_chart(fig_waterfall, use_container_width=True)
    st.success("Projected Net Benefit: Strong ROI through volume recovery and reduced refunds.")