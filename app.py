"""
Foundry IQ Workshop - Interactive Web UI

Visual demonstration of Foundry IQ's agentic retrieval pipeline
with Azure AI Foundry portal-style dark theme.

Run with: streamlit run app.py
"""

import streamlit as st
import html as html_escape  # For escaping chunk content in citations

# Page configuration
st.set_page_config(
    page_title="Foundry IQ | Agentic Retrieval",
    page_icon="https://azure.microsoft.com/favicon.ico",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Dark theme CSS matching Foundry portal
st.markdown("""
<style>
    /* Global dark theme */
    .stApp {
        background: linear-gradient(180deg, #1a1a2e 0%, #16213e 100%);
        color: #ffffff;
        font-family: 'Segoe UI', -apple-system, BlinkMacSystemFont, sans-serif;
    }
    
    /* Hide Streamlit elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    .stDeployButton {display: none;}
    header[data-testid="stHeader"] {display: none;}
    [data-testid="stToolbar"] {display: none;}
    .stAppDeployButton {display: none;}
    button[kind="header"] {display: none;}
    
    /* Top navigation bar */
    .top-nav {
        display: flex;
        align-items: center;
        padding: 1rem 2rem;
        background: rgba(0,0,0,0.3);
        border-bottom: 1px solid rgba(255,255,255,0.1);
        margin: -1rem -1rem 2rem -1rem;
    }
    
    .nav-logo {
        display: flex;
        align-items: center;
        gap: 0.5rem;
        font-weight: 600;
        font-size: 1rem;
    }
    
    .nav-logo svg {
        width: 24px;
        height: 24px;
    }
    
    .nav-project {
        margin-left: 1rem;
        padding: 0.5rem 1rem;
        background: rgba(255,255,255,0.1);
        border-radius: 6px;
        font-size: 0.9rem;
    }
    
    .nav-links {
        margin-left: auto;
        display: flex;
        gap: 2rem;
    }
    
    .nav-link {
        color: rgba(255,255,255,0.7);
        text-decoration: none;
        font-size: 0.9rem;
        cursor: pointer;
        transition: color 0.2s;
    }
    
    .nav-link:hover, .nav-link.active {
        color: #ffffff;
    }
    
    /* Welcome section */
    .welcome-section {
        text-align: center;
        padding: 3rem 0;
    }
    
    .welcome-title {
        font-size: 2.5rem;
        font-weight: 300;
        margin-bottom: 1.5rem;
        color: #ffffff;
    }
    
    .start-button {
        background: linear-gradient(135deg, #7c3aed 0%, #a855f7 100%);
        color: white;
        border: none;
        padding: 0.75rem 2rem;
        border-radius: 8px;
        font-size: 1rem;
        cursor: pointer;
        display: inline-flex;
        align-items: center;
        gap: 0.5rem;
    }
    
    /* Project info bar */
    .project-info {
        display: flex;
        justify-content: center;
        gap: 2rem;
        margin-top: 2rem;
        padding: 1rem 2rem;
        background: rgba(0,0,0,0.2);
        border-radius: 8px;
    }
    
    .project-info-item {
        text-align: center;
    }
    
    .project-info-label {
        font-size: 0.75rem;
        color: rgba(255,255,255,0.5);
        margin-bottom: 0.25rem;
    }
    
    .project-info-value {
        font-size: 0.9rem;
        color: rgba(255,255,255,0.9);
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }
    
    /* Section headers */
    .section-header {
        font-size: 1.1rem;
        font-weight: 600;
        margin: 2rem 0 1rem 0;
        color: #ffffff;
    }
    
    /* Feature cards (modern glass morphism) */
    .feature-cards {
        display: grid;
        grid-template-columns: repeat(2, 1fr);
        gap: 1.5rem;
        margin: 1rem 0;
    }
    
    .feature-card {
        background: linear-gradient(135deg, rgba(76, 29, 149, 0.6) 0%, rgba(124, 58, 237, 0.4) 100%);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(167, 139, 250, 0.3);
        border-radius: 16px;
        padding: 2rem;
        min-height: 180px;
        cursor: pointer;
        transition: all 0.3s ease;
        position: relative;
        overflow: hidden;
        text-align: center;
    }
    
    .feature-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 1px;
        background: linear-gradient(90deg, transparent, rgba(255,255,255,0.4), transparent);
    }
    
    .feature-card:hover {
        transform: translateY(-6px);
        box-shadow: 0 20px 40px rgba(124, 58, 237, 0.4), 0 0 60px rgba(167, 139, 250, 0.15);
        border-color: rgba(167, 139, 250, 0.5);
        background: linear-gradient(135deg, rgba(76, 29, 149, 0.8) 0%, rgba(124, 58, 237, 0.6) 100%);
    }
    
    .feature-card-icon {
        width: 48px;
        height: 48px;
        background: linear-gradient(135deg, rgba(255,255,255,0.25) 0%, rgba(255,255,255,0.1) 100%);
        border: 1px solid rgba(255,255,255,0.2);
        border-radius: 12px;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        margin: 0 auto 1.25rem auto;
        font-size: 1.4rem;
        font-weight: 700;
        color: #ffffff;
        box-shadow: 0 4px 12px rgba(0,0,0,0.2);
    }
    
    .feature-card-title {
        font-weight: 700;
        font-size: 1.15rem;
        margin-bottom: 0.75rem;
        color: #ffffff;
        letter-spacing: -0.01em;
    }
    
    .feature-card-desc {
        font-size: 0.9rem;
        color: rgba(255,255,255,0.75);
        line-height: 1.5;
    }
    
    /* Work cards (dark) */
    .work-cards {
        display: grid;
        grid-template-columns: repeat(4, 1fr);
        gap: 1rem;
        margin: 1rem 0;
    }
    
    .work-card {
        background: rgba(255,255,255,0.05);
        border: 1px solid rgba(255,255,255,0.1);
        border-radius: 8px;
        padding: 1.25rem;
        cursor: pointer;
        transition: background 0.2s, border-color 0.2s;
    }
    
    .work-card:hover {
        background: rgba(255,255,255,0.08);
        border-color: rgba(255,255,255,0.2);
    }
    
    .work-card-title {
        font-weight: 600;
        margin-bottom: 0.25rem;
        color: #ffffff;
    }
    
    .work-card-meta {
        font-size: 0.8rem;
        color: rgba(255,255,255,0.5);
    }
    
    /* Query autopsy page styles */
    .query-section {
        background: rgba(0,0,0,0.2);
        border-radius: 12px;
        padding: 1.5rem;
        margin: 1rem 0;
    }
    
    .query-input-container {
        display: flex;
        gap: 1rem;
        align-items: flex-end;
    }
    
    .query-input {
        flex: 1;
        background: rgba(255,255,255,0.05);
        border: 1px solid rgba(255,255,255,0.2);
        border-radius: 8px;
        padding: 1rem;
        color: #ffffff;
        font-size: 1rem;
    }
    
    .query-input:focus {
        border-color: #7c3aed;
        outline: none;
    }
    
    /* Pipeline stage */
    .pipeline-stage {
        background: rgba(255,255,255,0.03);
        border: 1px solid rgba(255,255,255,0.1);
        border-radius: 8px;
        margin: 1rem 0;
        overflow: hidden;
    }
    
    .pipeline-stage-header {
        display: flex;
        align-items: center;
        padding: 1rem 1.5rem;
        background: rgba(255,255,255,0.05);
        border-bottom: 1px solid rgba(255,255,255,0.1);
        cursor: pointer;
    }
    
    .pipeline-stage-number {
        width: 28px;
        height: 28px;
        background: linear-gradient(135deg, #7c3aed 0%, #a855f7 100%);
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 0.85rem;
        font-weight: 600;
        margin-right: 1rem;
    }
    
    .pipeline-stage-title {
        font-weight: 600;
        flex: 1;
    }
    
    .pipeline-stage-meta {
        font-size: 0.85rem;
        color: rgba(255,255,255,0.5);
    }
    
    .pipeline-stage-content {
        padding: 1.5rem;
    }
    
    /* Activity log item */
    .activity-item {
        display: flex;
        align-items: center;
        padding: 0.75rem 1rem;
        background: rgba(255,255,255,0.03);
        border-radius: 6px;
        margin: 0.5rem 0;
        border-left: 3px solid #7c3aed;
    }
    
    .activity-badge {
        padding: 0.25rem 0.75rem;
        border-radius: 4px;
        font-size: 0.75rem;
        font-weight: 500;
        margin-right: 1rem;
        min-width: 90px;
        text-align: center;
    }
    
    .activity-badge.planning { background: #7c3aed; }
    .activity-badge.search { background: #059669; }
    .activity-badge.reasoning { background: #d97706; }
    .activity-badge.synthesis { background: #0891b2; }
    
    .activity-details {
        font-size: 0.85rem;
        color: rgba(255,255,255,0.7);
    }
    
    /* Search result */
    .search-result {
        display: flex;
        align-items: center;
        padding: 0.75rem 1rem;
        background: rgba(255,255,255,0.03);
        border: 1px solid rgba(255,255,255,0.1);
        border-radius: 6px;
        margin: 0.5rem 0;
    }
    
    .search-query-text {
        flex: 1;
        font-family: 'Consolas', 'Monaco', monospace;
        color: #a5b4fc;
    }
    
    .search-result-badge {
        background: #059669;
        color: white;
        padding: 0.25rem 0.5rem;
        border-radius: 4px;
        font-size: 0.75rem;
        font-weight: 500;
    }
    
    /* Citation */
    .citation-item {
        background: rgba(255,255,255,0.03);
        border-left: 3px solid #7c3aed;
        padding: 1rem;
        margin: 0.5rem 0;
        border-radius: 0 6px 6px 0;
    }
    
    .citation-title {
        font-weight: 600;
        color: #ffffff;
    }
    
    .citation-score {
        background: #7c3aed;
        color: white;
        padding: 0.125rem 0.5rem;
        border-radius: 4px;
        font-size: 0.75rem;
        margin-left: 0.5rem;
    }
    
    .citation-url {
        font-size: 0.8rem;
        color: #a5b4fc;
        margin-top: 0.25rem;
    }
    
    /* Answer box */
    .answer-box {
        background: rgba(124, 58, 237, 0.1);
        border: 1px solid rgba(124, 58, 237, 0.3);
        border-radius: 8px;
        padding: 1.5rem;
        line-height: 1.6;
    }
    
    /* Metrics row */
    .metrics-row {
        display: grid;
        grid-template-columns: repeat(5, 1fr);
        gap: 1rem;
        margin: 1rem 0;
    }
    
    .metric-item {
        background: rgba(255,255,255,0.03);
        border: 1px solid rgba(255,255,255,0.1);
        border-radius: 8px;
        padding: 1rem;
        text-align: center;
    }
    
    .metric-value {
        font-size: 1.5rem;
        font-weight: 600;
        color: #a5b4fc;
    }
    
    .metric-label {
        font-size: 0.8rem;
        color: rgba(255,255,255,0.5);
        margin-top: 0.25rem;
    }
    
    /* Status indicator */
    .status-live {
        display: inline-flex;
        align-items: center;
        gap: 0.5rem;
        background: rgba(5, 150, 105, 0.2);
        color: #34d399;
        padding: 0.25rem 0.75rem;
        border-radius: 4px;
        font-size: 0.85rem;
    }
    
    .status-dot {
        width: 8px;
        height: 8px;
        background: #34d399;
        border-radius: 50%;
    }
    
    /* Streamlit overrides */
    .stTextInput > div > div > input {
        background: #ffffff;
        border: 1px solid rgba(255,255,255,0.2);
        color: #000000;
    }
    
    .stSelectbox > div > div {
        background: rgba(255,255,255,0.05);
        border: 1px solid rgba(255,255,255,0.2);
    }
    
    .stSelectbox label {
        color: #ffffff !important;
    }
    
    .stSelectbox label p {
        color: #ffffff !important;
    }
    
    [data-testid="stWidgetLabel"] {
        color: #ffffff !important;
    }
    
    [data-testid="stWidgetLabel"] p {
        color: #ffffff !important;
    }
    
    /* Force all labels white */
    label, .stSelectbox label, p, span {
        color: #ffffff !important;
    }
    
    [data-baseweb="select"] {
        color: #ffffff !important;
    }
    
    [data-baseweb="select"] > div {
        color: #ffffff !important;
    }
    
    .stSelectbox [data-baseweb="select"] span {
        color: rgba(255,255,255,0.5) !important;
    }
    
    .stButton > button {
        background: linear-gradient(135deg, #7c3aed 0%, #a855f7 100%);
        color: white;
        border: none;
        padding: 0.5rem 1.5rem;
        font-weight: 500;
    }
    
    .stButton > button:hover {
        background: linear-gradient(135deg, #6d28d9 0%, #9333ea 100%);
    }
    
    .stExpander {
        background: rgba(255,255,255,0.03);
        border: 1px solid rgba(255,255,255,0.1);
        border-radius: 8px;
    }
    
    .stExpander > details > summary {
        color: #ffffff !important;
        background: rgba(30, 30, 50, 0.95) !important;
    }
    
    .stExpander > details > summary p,
    .stExpander > details > summary span {
        color: #ffffff !important;
    }
    
    /* Force expander content text to be visible */
    .stExpander [data-testid="stExpanderDetails"] {
        background: rgba(20, 20, 40, 0.95);
        color: #ffffff;
    }
    
    .stExpander [data-testid="stExpanderDetails"] p,
    .stExpander [data-testid="stExpanderDetails"] span,
    .stExpander [data-testid="stExpanderDetails"] div {
        color: #ffffff !important;
    }
    
    div[data-testid="stMetricValue"] {
        color: #a5b4fc;
    }
    
    div[data-testid="stMetricLabel"] {
        color: rgba(255,255,255,0.5);
    }
    
    .stMarkdown {
        color: rgba(255,255,255,0.9);
    }
    
    /* Code blocks - force dark background with light text */
    .stCodeBlock {
        background: rgba(0,0,0,0.5) !important;
    }
    
    .stCodeBlock code {
        background: rgba(30, 30, 50, 0.95) !important;
        color: #e0e0e0 !important;
    }
    
    .stCodeBlock pre {
        background: rgba(30, 30, 50, 0.95) !important;
    }
    
    [data-testid="stCodeBlock"] {
        background: rgba(30, 30, 50, 0.95) !important;
    }
    
    [data-testid="stCodeBlock"] code,
    [data-testid="stCodeBlock"] pre {
        background: rgba(30, 30, 50, 0.95) !important;
        color: #e0e0e0 !important;
    }
    
    /* Slider styling */
    .stSlider label,
    .stSlider label p {
        color: #ffffff !important;
    }
    
    .stSlider [data-testid="stTickBarMin"],
    .stSlider [data-testid="stTickBarMax"] {
        color: #ffffff !important;
    }
    
    /* General text overrides for dark theme */
    [data-testid="stAppViewContainer"] p,
    [data-testid="stAppViewContainer"] span,
    [data-testid="stAppViewContainer"] label {
        color: #ffffff;
    }
    
    /* Column content */
    .stColumn p, .stColumn span, .stColumn div {
        color: #ffffff;
    }
    
    /* Tooltip/help icon styling */
    [data-testid="stTooltipIcon"] {
        color: rgba(255,255,255,0.6) !important;
    }
    
    [data-testid="stTooltipContent"],
    [data-testid="stTooltipContent"] p,
    [data-testid="stTooltipContent"] span {
        background-color: #1e1e2e !important;
        color: #ffffff !important;
    }
    
    /* Tooltip hover popup */
    .stTooltipContent, .stTooltip > div {
        background-color: #1e1e2e !important;
        color: #ffffff !important;
        border: 1px solid rgba(255,255,255,0.2) !important;
    }
</style>
""", unsafe_allow_html=True)


def main():
    if 'page' not in st.session_state:
        st.session_state['page'] = "home"
    
    if st.session_state['page'] == "home":
        show_home()
    elif st.session_state['page'] == "autopsy":
        show_query_autopsy()
    elif st.session_state['page'] == "reasoning":
        show_reasoning_comparison()


def show_home():
    # Welcome section with gradient text
    st.markdown("""
    <div class="welcome-section" style="padding: 2rem 0 3rem 0;">
        <h1 style="font-size: 2.8rem; font-weight: 700; background: linear-gradient(135deg, #fff 0%, #a78bfa 50%, #7c3aed 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent; margin-bottom: 0.5rem;">
            Foundry IQ Workshop
        </h1>
        <p style="color: rgba(255,255,255,0.6); font-size: 1.1rem; max-width: 600px; margin: 0 auto;">
            Explore the agentic retrieval pipeline
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Workshop modules - cards only, no section header
    col1, col2 = st.columns(2, gap="large")
    
    with col1:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-card-icon">
                <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                    <circle cx="11" cy="11" r="8"></circle>
                    <path d="m21 21-4.35-4.35"></path>
                </svg>
            </div>
            <div class="feature-card-title">Query Autopsy</div>
            <div class="feature-card-desc">Visualize the 5-stage agentic retrieval pipeline in real-time as your query is processed.</div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Open Query Autopsy", key="btn_autopsy", width='stretch'):
            st.session_state['page'] = "autopsy"
            st.rerun()
    
    with col2:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-card-icon">
                <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                    <path d="M12 2v4m0 12v4M4.93 4.93l2.83 2.83m8.48 8.48l2.83 2.83M2 12h4m12 0h4M4.93 19.07l2.83-2.83m8.48-8.48l2.83-2.83"></path>
                </svg>
            </div>
            <div class="feature-card-title">Reasoning Effort</div>
            <div class="feature-card-desc">Compare reasoning effort levels. Toggle between Answer Synthesis and Extractive Data modes.</div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Try Reasoning Levels", key="btn_reasoning", width='stretch'):
            st.session_state['page'] = "reasoning"
            st.rerun()
    
    # Documentation links section
    st.markdown("""
    <div style="margin-top: 2rem;">
        <div style="text-align: center; color: rgba(255,255,255,0.5); font-size: 0.8rem; margin-bottom: 0.75rem;">
            Resources
        </div>
        <div style="display: flex; justify-content: center; gap: 1.5rem; flex-wrap: wrap;">
            <a href="https://learn.microsoft.com/azure/ai-foundry/agents/concepts/what-is-foundry-iq" target="_blank" 
               style="color: #a78bfa; text-decoration: none; font-size: 0.9rem;">
               Documentation
            </a>
            <span style="color: rgba(255,255,255,0.2);">|</span>
            <a href="https://devblogs.microsoft.com/foundry/foundry-iq-agent-framework-integration/" target="_blank" 
               style="color: #a78bfa; text-decoration: none; font-size: 0.9rem;">
               Agent Framework Blog
            </a>
            <span style="color: rgba(255,255,255,0.2);">|</span>
            <a href="https://aka.ms/AISearch-KB-evals" target="_blank" 
               style="color: #a78bfa; text-decoration: none; font-size: 0.9rem;">
               Evaluation Results
            </a>
            <span style="color: rgba(255,255,255,0.2);">|</span>
            <a href="https://youtu.be/bHL1jbWjJUc" target="_blank" 
               style="color: #a78bfa; text-decoration: none; font-size: 0.9rem;">
               Video
            </a>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Key stats callout
    st.markdown("""
    <div style="background: linear-gradient(135deg, rgba(34, 197, 94, 0.15), rgba(34, 197, 94, 0.05)); 
                border: 1px solid rgba(34, 197, 94, 0.3); border-radius: 8px; 
                padding: 1rem; margin: 1.5rem 0; text-align: center;">
        <span style="color: #22c55e; font-weight: 600; font-size: 1.1rem;">36% improvement</span>
        <span style="color: rgba(255,255,255,0.7);"> in response relevance on complex multi-hop queries vs traditional RAG</span>
    </div>
    """, unsafe_allow_html=True)
    
    # Agentic Retrieval Pipeline Diagram
    st.markdown('<div class="section-header" style="margin-top: 2.5rem;">Agentic Retrieval Pipeline</div>', unsafe_allow_html=True)
    
    import os
    image_path = os.path.join(os.path.dirname(__file__), "pipeline.png")
    if os.path.exists(image_path):
        st.image(image_path, width='stretch')


def show_query_autopsy():
    st.markdown("""
    <div style="display: flex; align-items: center; margin-bottom: 2rem;">
        <h2 style="margin: 0; flex: 1;">Query Autopsy</h2>
        <span class="status-live"><span class="status-dot"></span> Connected to Foundry IQ</span>
    </div>
    """, unsafe_allow_html=True)
    
    # Back button
    if st.button("Back to Home"):
        st.session_state['page'] = "home"
        st.rerun()
    
    # Client setup
    client = None
    try:
        from workshop.client import create_demo_client
        client = create_demo_client()
    except Exception as e:
        st.error(f"Could not connect: {e}")
        return
    
    st.markdown("---")
    
    # Query input
    sample_queries = [
        "What is the vacation and parental leave policy?",
        "Tell me about employee benefits and time off",
        "Compare our parental leave to industry standards",
    ]
    
    col1, col2 = st.columns([4, 1])
    with col1:
        query = st.text_input("Enter your query", value=sample_queries[0], label_visibility="collapsed", 
                             placeholder="Ask about HR policies, benefits, etc.")
    with col2:
        run_btn = st.button("Run Query", type="primary", width='stretch')
    
    # Controls row
    ctrl_col1, ctrl_col2 = st.columns(2)
    with ctrl_col1:
        effort = st.select_slider("Retrieval Effort", options=["minimal", "low", "medium"], value="low")
    with ctrl_col2:
        output_mode = st.radio(
            "Output Mode",
            options=["answer_synthesis", "extractive_data"],
            format_func=lambda x: "Answer Synthesis" if x == "answer_synthesis" else "Extractive Data (shows chunks)",
            horizontal=True,
            help="Answer Synthesis: LLM generates response. Extractive Data: Returns raw chunks with content visible."
        )
    
    # Note: Minimal effort only supports extractive_data
    if effort == "minimal" and output_mode == "answer_synthesis":
        st.info("Minimal effort only supports Extractive Data mode. Switching automatically.")
        output_mode = "extractive_data"
    
    if run_btn and query:
        run_query_autopsy(query, effort, client, output_mode)


def run_query_autopsy(query: str, effort: str, client, output_mode: str = "answer_synthesis"):
    import time as time_module
    
    # Use status container for live updates
    with st.status("Executing Foundry IQ Agentic Retrieval...", expanded=True) as status:
        
        # Stage 1: Query Planning (different behavior by effort level)
        if effort == "minimal":
            status.update(label="Stage 1: Direct Search (No Query Planning)...", state="running")
            st.write("Minimal effort: Skipping query planning, executing direct search...")
        else:
            status.update(label="Stage 1: Query Planning...", state="running")
            st.write("Analyzing query and planning retrieval strategy...")
        
        # Execute the API call
        try:
            trace = client.retrieve_with_trace(query=query, retrieval_effort=effort, output_mode=output_mode)
        except Exception as e:
            status.update(label="Error", state="error")
            st.error(f"Error: {e}")
            return
        
        if not trace:
            status.update(label="No results", state="error")
            return
        
        # Now progressively reveal each stage
        time_module.sleep(0.3)  # Brief pause for visual effect
        
        # Update Stage 1 with results (effort-aware)
        if effort == "minimal":
            st.write("Direct search executed (no query decomposition)")
        elif trace.query_planning_time_ms > 0:
            st.write(f"Query planned in **{trace.query_planning_time_ms:.0f}ms**")
            if trace.query_planning_tokens:
                st.write(f"Tokens: {trace.query_planning_tokens.get('input', 0)} in / {trace.query_planning_tokens.get('output', 0)} out")
        else:
            st.write("Query planning complete")
        
        # Stage 2: Source Selection
        time_module.sleep(0.2)
        status.update(label="Stage 2: Source Selection...", state="running")
        if trace.selected_sources:
            sources = [src.get('name', str(src)) if isinstance(src, dict) else str(src) for src in trace.selected_sources]
            st.write(f"Selected sources: **{', '.join(sources)}**")
        else:
            st.write("Using all available knowledge sources")
        
        # Stage 3: Parallel Execution
        time_module.sleep(0.2)
        status.update(label="Stage 3: Parallel Search Execution...", state="running")
        if trace.parallel_searches:
            st.write(f"Executing **{len(trace.parallel_searches)} parallel searches**...")
            for search in trace.parallel_searches:
                q = search.get('query', 'N/A')
                src = search.get('source', '')
                cnt = search.get('results_count', 0)
                ms = search.get('duration_ms', 0)
                st.write(f"  - `{q}` → {src} ({cnt} results, {ms:.0f}ms)")
        
        # Stage 4: Reranking
        time_module.sleep(0.2)
        status.update(label="Stage 4: Semantic Reranking...", state="running")
        if trace.citations:
            st.write(f"Reranking **{len(trace.citations)} documents** across sources...")
        
        # Stage 5: Synthesis (effort-aware)
        time_module.sleep(0.2)
        if effort == "minimal":
            status.update(label="Stage 5: Result Merging (No Synthesis)...", state="running")
            st.write("Minimal effort: Returning merged results without LLM synthesis...")
        else:
            status.update(label="Stage 5: Answer Synthesis...", state="running")
            st.write("Generating response from retrieved content...")
        
        time_module.sleep(0.3)
        status.update(label="Complete!", state="complete")
    
    # Now show full detailed results below
    show_detailed_results(query, trace, effort, output_mode)


def show_detailed_results(query: str, trace, effort: str, output_mode: str = "answer_synthesis"):
    """Show the detailed stage-by-stage results after live execution (Pablo Castro-style layout)."""
    
    # Calculate session overview stats
    iterations = trace.iteration_count if hasattr(trace, 'iteration_count') and trace.iteration_count > 0 else 1
    total_queries = trace.total_queries if hasattr(trace, 'total_queries') else len(trace.parallel_searches)
    sources_count = len(trace.selected_sources)
    total_activities = len(trace.activity_log)
    
    # Calculate average planning tokens (output tokens per planning phase)
    planning_entries = [e for e in trace.activity_log if 'QueryPlanning' in e.get('type', '')]
    avg_planning_tokens = 0
    if planning_entries:
        total_output = sum(e.get('output_tokens', 0) for e in planning_entries)
        avg_planning_tokens = total_output // len(planning_entries)
    
    # Get reasoning tokens from activity log
    reasoning_entries = [e for e in trace.activity_log if 'AgenticReasoning' in e.get('type', '')]
    reasoning_tokens = sum(e.get('reasoning_tokens', 0) for e in reasoning_entries)
    
    # Effort-aware display values
    is_minimal = effort == "minimal"
    is_extractive = output_mode == "extractive_data"
    iterations_display = "-" if is_minimal else str(iterations)
    iterations_desc = "No query planning (Minimal)" if is_minimal else "Distinct planning cycles executed."
    planning_tokens_display = "-" if is_minimal else str(avg_planning_tokens)
    planning_tokens_desc = "Skipped (Minimal effort)" if is_minimal else "Average output tokens per planning phase."
    
    # Session Overview Header (like Pablo's demo) - using Streamlit columns for reliability
    st.markdown("""
<div style="background: rgba(30, 30, 50, 0.6); border: 1px solid rgba(255,255,255,0.1); 
            border-radius: 12px; padding: 1.5rem; margin-bottom: 1.5rem;">
    <div style="font-size: 1.25rem; font-weight: 600; margin-bottom: 0.5rem; color: #fff;">Session Overview</div>
</div>
""", unsafe_allow_html=True)
    
    effort_badge_color = {'minimal': '#94a3b8', 'low': '#60a5fa', 'medium': '#a78bfa'}.get(effort, '#60a5fa')
    st.markdown(f"""<div style="color: rgba(255,255,255,0.6); font-size: 0.9rem; margin-bottom: 1rem;">
Retrieval completed for: "{query[:100]}{'...' if len(query) > 100 else ''}" 
<span style="background: {effort_badge_color}22; color: {effort_badge_color}; padding: 2px 8px; border-radius: 4px; font-size: 0.8rem; margin-left: 0.5rem;">{effort.upper()} EFFORT</span>
</div>""", unsafe_allow_html=True)
    
    # Use Streamlit columns for the 4 metric cards
    overview_cols = st.columns(4)
    
    with overview_cols[0]:
        st.markdown(f"""<div style="background: rgba(139, 92, 246, 0.1); border: 1px solid rgba(139, 92, 246, 0.3); border-radius: 8px; padding: 1rem;">
<div style="color: rgba(255,255,255,0.5); font-size: 0.7rem; text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 0.5rem;">Iterations</div>
<div style="font-size: 2rem; font-weight: 700; color: #a78bfa; margin-bottom: 0.25rem;">{iterations_display}</div>
<div style="color: rgba(255,255,255,0.4); font-size: 0.75rem;">{iterations_desc}</div>
</div>""", unsafe_allow_html=True)
    
    with overview_cols[1]:
        st.markdown(f"""<div style="background: rgba(96, 165, 250, 0.1); border: 1px solid rgba(96, 165, 250, 0.3); border-radius: 8px; padding: 1rem;">
<div style="color: rgba(255,255,255,0.5); font-size: 0.7rem; text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 0.5rem;">Activities</div>
<div style="font-size: 2rem; font-weight: 700; color: #60a5fa; margin-bottom: 0.25rem;">{total_activities}</div>
<div style="color: rgba(255,255,255,0.4); font-size: 0.75rem;">Aggregate phases processed this run.</div>
</div>""", unsafe_allow_html=True)
    
    with overview_cols[2]:
        st.markdown(f"""<div style="background: rgba(34, 197, 94, 0.1); border: 1px solid rgba(34, 197, 94, 0.3); border-radius: 8px; padding: 1rem;">
<div style="color: rgba(255,255,255,0.5); font-size: 0.7rem; text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 0.5rem;">Retrieval Calls</div>
<div style="font-size: 2rem; font-weight: 700; color: #22c55e; margin-bottom: 0.25rem;">{total_queries}</div>
<div style="color: rgba(255,255,255,0.4); font-size: 0.75rem;">Across {sources_count} knowledge source{'s' if sources_count != 1 else ''}.</div>
</div>""", unsafe_allow_html=True)
    
    with overview_cols[3]:
        st.markdown(f"""<div style="background: rgba(251, 191, 36, 0.1); border: 1px solid rgba(251, 191, 36, 0.3); border-radius: 8px; padding: 1rem;">
<div style="color: rgba(255,255,255,0.5); font-size: 0.7rem; text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 0.5rem;">Planning Tokens</div>
<div style="font-size: 2rem; font-weight: 700; color: #fbbf24; margin-bottom: 0.25rem;">{planning_tokens_display}</div>
<div style="color: rgba(255,255,255,0.4); font-size: 0.75rem;">{planning_tokens_desc}</div>
</div>""", unsafe_allow_html=True)
    
    # Group activities by iteration (each QueryPlanning starts a new iteration)
    iteration_groups = []
    current_iteration = None
    activity_idx = 0
    
    for entry in trace.activity_log:
        if 'QueryPlanning' in entry.get('type', ''):
            if current_iteration is not None:
                iteration_groups.append(current_iteration)
            current_iteration = {
                'number': len(iteration_groups) + 1,
                'planning': entry,
                'retrievals': [],
            }
        elif 'AzureBlob' in entry.get('type', ''):
            if current_iteration is not None:
                current_iteration['retrievals'].append(entry)
    
    if current_iteration is not None:
        iteration_groups.append(current_iteration)
    
    # If no iteration groups found, create one from parallel_searches
    if not iteration_groups and trace.parallel_searches:
        iteration_groups = [{
            'number': 1,
            'planning': {
                'input_tokens': trace.query_planning_tokens.get('input', 0),
                'output_tokens': trace.query_planning_tokens.get('output', 0),
                'elapsed_ms': trace.query_planning_time_ms,
            },
            'retrievals': trace.parallel_searches,
        }]
    
    # Show per-iteration sections (like Pablo's demo) - only for Low/Medium
    if not is_minimal and iteration_groups:
        for iteration in iteration_groups:
            num = iteration['number']
            planning = iteration['planning']
            retrievals = iteration['retrievals']
            
            # Get planning stats
            input_tokens = planning.get('input_tokens', 0)
            output_tokens = planning.get('output_tokens', 0)
            elapsed_ms = planning.get('elapsed_ms', 0)
            
            st.markdown(f"""
            <div style="display: flex; align-items: center; gap: 1rem; margin: 1.5rem 0 1rem 0;">
                <div style="background: linear-gradient(135deg, #8b5cf6, #6366f1); width: 32px; height: 32px; 
                            border-radius: 50%; display: flex; align-items: center; justify-content: center; 
                            font-weight: 700; color: white;">{num}</div>
                <span style="font-size: 1.25rem; font-weight: 600; color: white;">Iteration {num}</span>
                <span style="background: rgba(139, 92, 246, 0.2); color: #a78bfa; padding: 4px 12px; 
                            border-radius: 20px; font-size: 0.8rem;">Query Planning</span>
                <span style="background: rgba(96, 165, 250, 0.2); color: #60a5fa; padding: 4px 12px; 
                            border-radius: 20px; font-size: 0.8rem;">{len(retrievals)} retrieval{'s' if len(retrievals) != 1 else ''}</span>
            </div>
            """, unsafe_allow_html=True)
            
            # Query Planning card
            st.markdown(f"""
            <div style="background: rgba(30, 30, 50, 0.6); border: 1px solid rgba(255,255,255,0.1); 
                        border-radius: 8px; padding: 1rem; margin-bottom: 1rem;">
                <div style="font-weight: 600; color: white; margin-bottom: 0.25rem;">Query Planning</div>
                <div style="color: rgba(255,255,255,0.5); font-size: 0.85rem; margin-bottom: 1rem;">
                    Decomposes the user request, selects sources, and drafts search variants.
                </div>
                <div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 1rem;">
                    <div>
                        <div style="color: rgba(255,255,255,0.4); font-size: 0.75rem; margin-bottom: 0.25rem;">Input tokens</div>
                        <div style="color: #60a5fa; font-weight: 600; font-family: monospace;">{input_tokens:,}</div>
                    </div>
                    <div>
                        <div style="color: rgba(255,255,255,0.4); font-size: 0.75rem; margin-bottom: 0.25rem;">Output tokens</div>
                        <div style="color: #60a5fa; font-weight: 600; font-family: monospace;">{output_tokens}</div>
                    </div>
                    <div>
                        <div style="color: rgba(255,255,255,0.4); font-size: 0.75rem; margin-bottom: 0.25rem;">Elapsed</div>
                        <div style="color: #60a5fa; font-weight: 600; font-family: monospace;">{elapsed_ms/1000:.2f}s</div>
                    </div>
                </div>
        </div>
        """, unsafe_allow_html=True)
        
        # Retrieval cards grid (organized by source like Pablo's demo)
        if retrievals:
            # Group retrievals by source
            sources_map = {}
            for ret in retrievals:
                src = ret.get('source', ret.get('knowledge_source_name', 'unknown'))
                if src not in sources_map:
                    sources_map[src] = []
                sources_map[src].append(ret)
            
            # Display as grid - up to 3 columns
            cols = st.columns(min(3, len(sources_map)))
            source_list = list(sources_map.items())
            
            for col_idx, col in enumerate(cols):
                if col_idx < len(source_list):
                    src_name, src_retrievals = source_list[col_idx]
                    
                    with col:
                        for ret in src_retrievals:
                            hits = ret.get('results_count', ret.get('count', 0))
                            ms = ret.get('duration_ms', ret.get('elapsed_ms', 0))
                            query_text = ret.get('query', ret.get('search_query', ''))
                            
                            # Use generic "Knowledge source" since we don't have URL info here
                            # The Referenced Materials section will show accurate source types
                            src_badge_color = '#94a3b8'
                            src_type = 'Knowledge source'
                            
                            st.markdown(f"""
                            <div style="background: rgba(30, 30, 50, 0.6); border: 1px solid rgba(255,255,255,0.1); 
                                        border-radius: 8px; padding: 1rem; margin-bottom: 0.75rem;">
                                <div style="font-weight: 600; color: white; margin-bottom: 0.25rem;">{src_name}</div>
                                <div style="color: rgba(255,255,255,0.4); font-size: 0.75rem; margin-bottom: 0.75rem;">{src_type}</div>
                                <div style="display: flex; gap: 0.5rem; margin-bottom: 0.75rem;">
                                    <span style="background: rgba(96, 165, 250, 0.2); color: #60a5fa; padding: 2px 8px; 
                                                border-radius: 4px; font-size: 0.75rem;">{hits} HITS</span>
                                    <span style="background: rgba(255,255,255,0.1); color: rgba(255,255,255,0.6); padding: 2px 8px; 
                                                border-radius: 4px; font-size: 0.75rem;">{ms:.0f}MS</span>
                                </div>
                                <div style="color: rgba(255,255,255,0.5); font-size: 0.75rem; margin-bottom: 0.25rem;">Query</div>
                                <div style="color: white; font-family: monospace; font-size: 0.8rem; 
                                            word-break: break-word;">{query_text}</div>
                            </div>
                            """, unsafe_allow_html=True)
    else:
        # Minimal effort: Show simple Direct Search section
        st.markdown("### Direct Search")
        st.markdown(f"""
        <div style="background: rgba(30, 30, 50, 0.6); border: 1px solid rgba(255,255,255,0.1); 
                    border-radius: 8px; padding: 1rem; margin-bottom: 1rem;">
            <div style="font-weight: 600; color: white; margin-bottom: 0.25rem;">Direct Search (No Query Planning)</div>
            <div style="color: rgba(255,255,255,0.5); font-size: 0.85rem; margin-bottom: 1rem;">
                Minimal effort bypasses LLM query planning. Searches executed directly with intent input.
            </div>
            <div style="color: #94a3b8;">
                <strong>{len(trace.parallel_searches)}</strong> search{'es' if len(trace.parallel_searches) != 1 else ''} executed across <strong>{sources_count}</strong> source{'s' if sources_count != 1 else ''}
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    # Result Assessment section (like Pablo's demo)
    if reasoning_entries:
        reasoning_effort_display = effort.upper() if effort else "LOW"
        st.markdown("### Result Assessment")
        
        st.markdown(f"""
        <div style="background: rgba(30, 30, 50, 0.6); border: 1px solid rgba(255,255,255,0.1); 
                    border-radius: 8px; padding: 1rem; margin-bottom: 1rem;">
            <div style="font-weight: 600; color: white; margin-bottom: 0.25rem;">Effort Assessment</div>
            <div style="color: rgba(255,255,255,0.5); font-size: 0.85rem; margin-bottom: 1rem;">
                Reports effort metrics for agentic retrieval.
            </div>
            <div style="display: flex; gap: 0.75rem;">
                <span style="background: rgba(139, 92, 246, 0.2); color: #a78bfa; padding: 4px 12px; 
                            border-radius: 4px; font-size: 0.85rem; font-weight: 600;">REASONING EFFORT: {reasoning_effort_display}</span>
                <span style="background: rgba(96, 165, 250, 0.2); color: #60a5fa; padding: 4px 12px; 
                            border-radius: 4px; font-size: 0.85rem; font-weight: 600;">{reasoning_tokens:,} REASONING TOKENS</span>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    # Stage 1: Query Planning (collapsed as we show it per-iteration)
    with st.expander("Stage 1: Query Planning (Details)", expanded=False):
        col1, col2 = st.columns([3, 1])
        with col1:
            st.markdown("**Original Query**")
            st.markdown(f"""<div style="background: rgba(30,30,50,0.95); padding: 12px 16px; border-radius: 6px; font-family: monospace; color: #e0e0e0; border: 1px solid rgba(255,255,255,0.1);">{query}</div>""", unsafe_allow_html=True)
            if trace.decomposed_queries:
                st.markdown("**Decomposed Sub-queries**")
                for i, sq in enumerate(trace.decomposed_queries, 1):
                    st.markdown(f"{i}. {sq}")
        with col2:
            if trace.query_planning_time_ms > 0:
                st.metric("Time", f"{trace.query_planning_time_ms:.0f}ms")
            if trace.query_planning_tokens:
                st.caption(f"Tokens: {trace.query_planning_tokens.get('input', 0)} in / {trace.query_planning_tokens.get('output', 0)} out")
    
    # Stage 2: Source Selection (collapsed - shown per-iteration above)
    with st.expander("Stage 2: Source Selection", expanded=False):
        if trace.selected_sources:
            for src in trace.selected_sources:
                name = src.get('name', src) if isinstance(src, dict) else str(src)
                st.markdown(f"""
                <div class="search-result">
                    <span style="flex: 1;">{name}</span>
                    <span class="search-result-badge">Selected</span>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.info("Knowledge base: workshop-demo-kb")
    
    # Stage 3: Parallel Execution (collapsed - shown per-iteration above)
    with st.expander("Stage 3: Parallel Execution", expanded=False):
        if trace.parallel_searches:
            for search in trace.parallel_searches:
                q = search.get('query', 'N/A')
                src = search.get('source', '')
                cnt = search.get('results_count', 0)
                ms = search.get('duration_ms', 0)
                
                st.markdown(f"""
                <div class="search-result">
                    <span class="search-query-text">"{q}"</span>
                    <span style="color: rgba(255,255,255,0.5); margin: 0 1rem; font-size: 0.85rem;">{src} | {ms:.0f}ms</span>
                    <span class="search-result-badge">{cnt} result{'s' if cnt != 1 else ''}</span>
                </div>
                """, unsafe_allow_html=True)
            
            total = sum(s.get('duration_ms', 0) for s in trace.parallel_searches)
            st.metric("Total Search Time", f"{total:.0f}ms")
    
    # Stage 4: Reranking
    with st.expander("Stage 4: Semantic Reranking", expanded=False):
        st.markdown("""
        <div style="font-size: 0.85rem; color: rgba(255,255,255,0.6); margin-bottom: 1rem;">
            The semantic reranker scores each document for relevance to the query using a cross-encoder model.
        </div>
        """, unsafe_allow_html=True)
        
        # Score scale legend
        st.markdown("""
        <div style="display: flex; gap: 1rem; margin-bottom: 0.75rem; font-size: 0.75rem; color: rgba(255,255,255,0.5);">
            <span>Score Scale (0-4):</span>
            <span style="color: #22c55e;">3.5-4.0 Excellent</span>
            <span style="color: #60a5fa;">2.5-3.5 Good</span>
            <span style="color: #fbbf24;">1.5-2.5 Moderate</span>
            <span style="color: #f87171;">0-1.5 Weak</span>
        </div>
        """, unsafe_allow_html=True)
        
        if trace.post_rerank_results or trace.citations:
            items = trace.post_rerank_results if trace.post_rerank_results else [
                {'title': c.get('title'), 'score': c.get('score', 0), 'source': c.get('source')}
                for c in trace.citations
            ]
            # Sort by score
            items = sorted(items, key=lambda x: x.get('score', 0) or 0, reverse=True)
            
            def get_score_color(s):
                if s >= 3.5: return '#22c55e'  # green - excellent
                elif s >= 2.5: return '#60a5fa'  # blue - good
                elif s >= 1.5: return '#fbbf24'  # yellow - moderate
                else: return '#f87171'  # red - weak
            
            for i, item in enumerate(items[:5], 1):
                title = item.get('title', f'Document {i}')
                score = item.get('score', 0) or 0
                source = item.get('source', '')
                # Find source from citations if not in item
                if not source:
                    for c in trace.citations:
                        if c.get('title') == title:
                            source = c.get('source', '')
                            break
                
                # Use columns for cleaner layout
                col_a, col_b = st.columns([4, 1])
                with col_a:
                    badge = " **[BEST MATCH]**" if i == 1 else ""
                    st.markdown(f"**{i}.** {title} *({source})*{badge}")
                with col_b:
                    score_color = get_score_color(score)
                    st.markdown(f"<span style='background: {score_color}22; color: {score_color}; padding: 4px 10px; border-radius: 4px;'>Score: {score:.2f}</span>", unsafe_allow_html=True)
    
    # Answer Synthesis section (Pablo-style) - effort-aware and mode-aware
    synthesis_elapsed = trace.aggregation_time_ms if trace.aggregation_time_ms else 0
    synthesis_input = trace.synthesis_tokens.get('input', 0) if trace.synthesis_tokens else 0
    synthesis_output = trace.synthesis_tokens.get('output', 0) if trace.synthesis_tokens else 0
    
    if is_minimal or is_extractive:
        # Minimal effort or Extractive mode: No answer synthesis
        st.markdown("### Extracted Data")
        mode_label = "Minimal effort" if is_minimal else "Extractive Data mode"
        st.markdown(f"""
        <div style="background: rgba(30, 30, 50, 0.6); border: 1px solid rgba(255,255,255,0.1); 
                    border-radius: 8px; padding: 1rem; margin-bottom: 1rem;">
            <div style="font-weight: 600; color: white; margin-bottom: 0.25rem;">Raw Chunk Extraction</div>
            <div style="color: rgba(255,255,255,0.5); font-size: 0.85rem; margin-bottom: 1rem;">
                {mode_label}: Returns ranked document chunks. No LLM answer synthesis.
            </div>
            <div style="background: rgba(96, 165, 250, 0.1); color: #60a5fa; padding: 0.75rem; border-radius: 4px;">
                Chunk content is visible in <strong>Referenced Materials</strong> below.
            </div>
        </div>
        """, unsafe_allow_html=True)
    else:
        # Low/Medium effort: Full answer synthesis
        st.markdown("### Answer Synthesis")
        
        st.markdown(f"""
        <div style="background: rgba(30, 30, 50, 0.6); border: 1px solid rgba(255,255,255,0.1); 
                    border-radius: 8px; padding: 1rem; margin-bottom: 1rem;">
            <div style="font-weight: 600; color: white; margin-bottom: 0.25rem;">Answer Synthesis</div>
            <div style="color: rgba(255,255,255,0.5); font-size: 0.85rem; margin-bottom: 1rem;">
                Builds the final response or structured output.
            </div>
            <div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 1rem;">
                <div>
                    <div style="color: rgba(255,255,255,0.4); font-size: 0.75rem; margin-bottom: 0.25rem;">Elapsed</div>
                    <div style="color: #60a5fa; font-weight: 600; font-family: monospace;">{synthesis_elapsed/1000:.2f}s</div>
                </div>
                <div>
                    <div style="color: rgba(255,255,255,0.4); font-size: 0.75rem; margin-bottom: 0.25rem;">Input tokens</div>
                    <div style="color: #60a5fa; font-weight: 600; font-family: monospace;">{synthesis_input:,}</div>
                </div>
                <div>
                    <div style="color: rgba(255,255,255,0.4); font-size: 0.75rem; margin-bottom: 0.25rem;">Output tokens</div>
                    <div style="color: #60a5fa; font-weight: 600; font-family: monospace;">{synthesis_output}</div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    # Answer Preview (like Pablo's demo) - only show for Answer Synthesis mode with actual response
    if trace.aggregated_response and not is_minimal and not is_extractive:
        import re
        response_text = trace.aggregated_response
        for idx, cit in enumerate(trace.citations):
            doc_name = cit.get('title', f'Document {idx}')
            response_text = re.sub(
                rf'\[ref_id:{idx}\]',
                f'<span style="background: rgba(139, 92, 246, 0.2); color: #a78bfa; padding: 2px 6px; border-radius: 4px; font-size: 0.85rem;">[{doc_name}]</span>',
                response_text
            )
        
        st.markdown(f"""
        <div style="background: rgba(30, 30, 50, 0.6); border: 1px solid rgba(255,255,255,0.1); 
                    border-radius: 8px; padding: 1rem; margin-bottom: 1.5rem;">
            <div style="font-weight: 600; color: white; margin-bottom: 0.25rem;">Answer Preview</div>
            <div style="color: rgba(255,255,255,0.5); font-size: 0.85rem; margin-bottom: 1rem;">
                The final synthesized response
            </div>
            <div style="background: rgba(139, 92, 246, 0.1); border-left: 3px solid #8b5cf6; padding: 1rem;">
                <span style="background: rgba(139, 92, 246, 0.3); color: #a78bfa; padding: 2px 8px; 
                            border-radius: 4px; font-size: 0.75rem; font-weight: 600; margin-bottom: 0.75rem; display: inline-block;">FINAL</span>
                <div style="color: rgba(255,255,255,0.9); line-height: 1.6; margin-top: 0.5rem;">{response_text}</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    # Referenced Materials section (Pablo-style)
    if trace.citations:
        st.markdown("### Referenced Materials")
        
        def get_score_color(s):
            if s >= 3.5: return '#22c55e'
            elif s >= 2.5: return '#60a5fa'
            elif s >= 1.5: return '#fbbf24'
            else: return '#f87171'
        
        def get_source_type_badge(source_name, url=''):
            """Determine source type badge like Pablo's demo (WEB, SHAREPOINT, ONELAKE, BLOB)."""
            src_lower = (source_name + ' ' + url).lower()
            # Check specific storage types FIRST (before generic http check)
            if 'blob.core.windows.net' in src_lower or 'blob' in src_lower:
                return ('BLOB', '#fbbf24')
            elif 'sharepoint' in src_lower:
                return ('SHAREPOINT', '#a78bfa')
            elif 'onelake' in src_lower or 'fabric.microsoft.com' in src_lower:
                return ('ONELAKE', '#22c55e')
            elif 'http' in src_lower:
                return ('WEB', '#60a5fa')
            else:
                # Use knowledge source name as badge
                return (source_name.upper()[:10] if source_name else 'SOURCE', '#94a3b8')
        
        for idx, cit in enumerate(trace.citations):
            title = cit.get('title', 'Reference')
            url = cit.get('url', '')
            source = cit.get('source', '')
            score = cit.get('score')
            chunk = cit.get('chunk', '')
            activity_source = cit.get('activity_source', '')
            
            # Build badges
            source_type, source_color = get_source_type_badge(source, url)
            source_badge = f'<span style="background: {source_color}22; color: {source_color}; padding: 2px 10px; border-radius: 4px; font-size: 0.75rem; font-weight: 600; margin-right: 0.5rem;">{source_type}</span>'
            
            score_badge = ''
            if score:
                sc = get_score_color(score)
                score_badge = f'<span style="background: {sc}22; color: {sc}; padding: 2px 10px; border-radius: 4px; font-size: 0.75rem; font-weight: 600;">SCORE: {score:.4f}</span>'
            
            # Create inline chunk preview (truncated to ~300 chars for card display)
            chunk_preview_html = ''
            if chunk:
                # Escape HTML and truncate for preview
                preview_text = html_escape.escape(chunk[:300]) + ('...' if len(chunk) > 300 else '')
                chunk_preview_html = f'<div style="color: rgba(255,255,255,0.7); font-size: 0.85rem; margin-top: 0.75rem; padding: 0.75rem; background: rgba(0,0,0,0.3); border-radius: 6px; line-height: 1.5; border-left: 3px solid {source_color};">{preview_text}</div>'
            else:
                # Show helpful message when chunk content isn't available
                chunk_preview_html = '<div style="color: rgba(255,255,255,0.4); font-size: 0.8rem; margin-top: 0.75rem; padding: 0.5rem; background: rgba(0,0,0,0.2); border-radius: 4px; font-style: italic;">Document used for answer synthesis (chunk content available in Extractive Data mode)</div>'
            
            st.markdown(f"""
            <div style="background: rgba(30, 30, 50, 0.6); border: 1px solid rgba(255,255,255,0.1); 
                        border-radius: 8px; padding: 1rem; margin-bottom: 0.75rem;">
                <div style="display: flex; align-items: center; gap: 0.5rem; margin-bottom: 0.5rem;">
                    <span style="color: rgba(255,255,255,0.5); font-size: 0.8rem;">Reference {idx}</span>
                    {source_badge}
                    {score_badge}
                </div>
                <div style="font-weight: 600; color: white; margin-bottom: 0.5rem;">{title}</div>
                <div style="color: rgba(255,255,255,0.4); font-size: 0.75rem; margin-bottom: 0.5rem;">Linked activity: Activity #{idx + 1}</div>
                <div style="color: rgba(255,255,255,0.4); font-size: 0.75rem; word-break: break-all;">URL: {url}</div>
                {chunk_preview_html}
            </div>
            """, unsafe_allow_html=True)
            
            # Full source data expander (like Pablo's demo) - for full content
            if chunk and len(chunk) > 300:
                with st.expander(f"Full source data", expanded=False):
                    display_chunk = chunk[:2000] + '...' if len(chunk) > 2000 else chunk
                    st.markdown(f"""
                    <div style="background: rgba(30, 30, 50, 0.95); border: 1px solid rgba(139, 92, 246, 0.3);
                                border-radius: 6px; padding: 12px; font-family: monospace; font-size: 0.85rem;
                                color: #e0e0e0; white-space: pre-wrap; max-height: 300px; overflow-y: auto;">
{display_chunk}
                    </div>
                    """, unsafe_allow_html=True)
    
    # Activity Log (collapsed - detailed iteration view shown above)
    with st.expander("Activity Log (Raw)", expanded=False):
        for entry in trace.activity_log:
            t = entry.get('type', '')
            if 'QueryPlanning' in t:
                badge_class, label = "planning", "Planning"
            elif 'AzureBlob' in t:
                badge_class, label = "search", "Search"
            elif 'AgenticReasoning' in t:
                badge_class, label = "reasoning", "Reasoning"
            elif 'AnswerSynthesis' in t:
                badge_class, label = "synthesis", "Synthesis"
            else:
                badge_class, label = "planning", t[:10]
            
            details = []
            if entry.get('input_tokens'):
                details.append(f"{entry.get('input_tokens')} in / {entry.get('output_tokens', 0)} out")
            if entry.get('knowledge_source_name'):
                details.append(f"Source: {entry.get('knowledge_source_name')}")
            if entry.get('search_query'):
                details.append(f'"{entry.get("search_query")}"')
            if entry.get('count'):
                details.append(f"{entry.get('count')} results")
            if entry.get('elapsed_ms'):
                details.append(f"{entry.get('elapsed_ms')}ms")
            if entry.get('reasoning_tokens'):
                details.append(f"{entry.get('reasoning_tokens')} reasoning tokens")
            if entry.get('effort'):
                details.append(f"Effort: {entry.get('effort')}")
            
            st.markdown(f"""
            <div class="activity-item">
                <span class="activity-badge {badge_class}">{label}</span>
                <span class="activity-details">{' | '.join(details)}</span>
            </div>
            """, unsafe_allow_html=True)
    
    # Performance Summary
    st.markdown("### Performance Summary")
    
    cols = st.columns(5)
    with cols[0]:
        st.metric("Total", f"{trace.total_time_ms:.0f}ms")
    with cols[1]:
        if trace.query_planning_time_ms > 0:
            st.metric("Planning", f"{trace.query_planning_time_ms:.0f}ms")
        else:
            st.metric("Planning", "N/A")
    with cols[2]:
        if trace.search_execution_time_ms > 0:
            st.metric("Search", f"{trace.search_execution_time_ms:.0f}ms")
        else:
            st.metric("Search", "N/A")
    with cols[3]:
        if trace.aggregation_time_ms > 0:
            st.metric("Synthesis", f"{trace.aggregation_time_ms:.0f}ms")
        else:
            st.metric("Synthesis", "N/A")
    with cols[4]:
        st.metric("Documents", len(trace.citations))
    
    st.markdown(f"""
    <div style="text-align: center; margin-top: 1rem; color: rgba(255,255,255,0.7);">
        Total: <strong>{trace.total_time_ms:.0f}ms</strong> | Effort: {effort.upper()} | 
        <span class="status-live"><span class="status-dot"></span> LIVE</span>
    </div>
    """, unsafe_allow_html=True)


def show_reasoning_comparison():
    """Side-by-side comparison of Low and Medium reasoning effort levels."""
    st.markdown("""
    <div style="display: flex; align-items: center; margin-bottom: 2rem;">
        <h2 style="margin: 0; flex: 1;">Reasoning Effort Comparison</h2>
        <span class="status-live"><span class="status-dot"></span> Connected to Foundry IQ</span>
    </div>
    """, unsafe_allow_html=True)
    
    # Back button
    if st.button("← Back to Home"):
        st.session_state['page'] = "home"
        st.rerun()
    
    # Client setup
    client = None
    try:
        from workshop.client import create_demo_client
        client = create_demo_client()
    except Exception as e:
        st.error(f"Could not connect: {e}")
        return
    
    st.markdown("---")
    
    # Output Mode Toggle
    st.markdown("### Output Mode")
    output_mode = st.radio(
        "Select output mode:",
        options=["Answer Synthesis", "Extractive Data"],
        horizontal=True,
        help="Answer Synthesis: LLM generates natural language responses. Extractive Data: Returns raw chunks (enables Minimal effort)."
    )
    
    # Dynamically set effort levels based on output mode
    if output_mode == "Extractive Data":
        available_efforts = ["minimal", "low", "medium"]
        mode_description = "Extractive Data mode returns raw text chunks. All reasoning effort levels are available."
    else:
        available_efforts = ["low", "medium"]
        mode_description = "Answer Synthesis mode uses LLM to generate responses. Only Low and Medium effort levels are available."
    
    st.markdown(f"""
    <div style="background: rgba(0,255,136,0.1); border-left: 3px solid #00ff88; padding: 1rem; margin-bottom: 1.5rem; border-radius: 4px;">
        <strong style="color: #00ff88;">How it works:</strong>
        <span style="color: #ffffff;">{mode_description} Enter a query below and we'll run it {len(available_efforts)} times to compare.</span>
    </div>
    """, unsafe_allow_html=True)
    
    # Reasoning effort levels info
    with st.expander("About Reasoning Effort Levels"):
        st.markdown("""
        <div style="color: #ffffff;">
        
        **Reasoning effort** controls the sophistication of the agentic retrieval pipeline.
        
        | Level | Input Type | Query Planning | Agentic Reasoning | Answer Synthesis | Re-planning |
        |-------|------------|----------------|-------------------|------------------|-------------|
        | **Minimal** | Intent Input (pre-decomposed) | None | None | None | None |
        | **Low** | Conversational | Single-pass LLM planning | Yes (~20K tokens) | Yes | None |
        | **Medium** | Conversational | Full LLM planning | Yes | Yes | Yes (Semantic Classifier) |
        
        ---
        
        **Minimal Effort:**
        - Takes "Intent Input" - queries should already be decomposed into search terms
        - Skips query planning entirely - goes directly to search
        - No answer synthesis - returns merged results with re-ranker scores only
        - Best for: Simple lookups, high-volume batch queries, cost optimization
        
        **Low Effort:**
        - Takes natural conversational input and decomposes into sub-queries
        - Single-pass query planning with source selection
        - Includes Agentic Reasoning phase (~20K reasoning tokens)
        - Full answer synthesis with citations
        - Best for: General Q&A, moderate complexity
        
        **Medium Effort:**
        - Full query planning with potential **iterative re-planning**
        - Uses a **Semantic Classifier** model to evaluate if results are sufficient
        - Can retry with new queries if initial results don't fully answer the question
        - Multiple iterations visible in Activity Log (multiple "Query Planning" entries)
        - Best for: Complex multi-part questions, research queries
        
        ---
        
        **Why is Minimal unavailable in Answer Synthesis mode?**
        
        Minimal effort skips both Query Planning and Answer Synthesis phases entirely. It only performs search and result merging. Use **Extractive Data** mode with Minimal to get raw document chunks with re-ranker scores.
        
        ---
        
        **Performance note:** Medium effort may sometimes complete faster than Low because the Semantic Classifier can determine sufficiency quickly, while Low always performs full reasoning.
        
        </div>
        """, unsafe_allow_html=True)
    
    # Query input
    sample_queries = [
        "What is the vacation and parental leave policy?",
        "How do I get started with the platform?",
        "Explain our security compliance measures",
    ]
    
    # Initialize query in session state if not present
    if 'reasoning_query' not in st.session_state:
        st.session_state['reasoning_query'] = ""
    
    # Sample query buttons
    st.markdown("<p style='color: rgba(255,255,255,0.6); font-size: 0.85rem;'>Sample queries:</p>", unsafe_allow_html=True)
    sample_cols = st.columns(3)
    for i, sq in enumerate(sample_queries):
        with sample_cols[i]:
            if st.button(sq[:40] + "..." if len(sq) > 40 else sq, key=f"sample_reason_{i}", width='stretch'):
                st.session_state['reasoning_query'] = sq
                st.rerun()
    
    # Query text input - uses session state
    query = st.text_input("Enter your query:", value=st.session_state['reasoning_query'], placeholder="Ask a question about your knowledge base...")
    st.session_state['reasoning_query'] = query  # Sync back to session state
    
    if st.button("Run Comparison", type="primary", width='stretch'):
        if not query:
            st.warning("Please enter a query first.")
            return
        
        import time
        import re
        results = {}
        # Set effort levels based on output mode selection
        effort_levels = available_efforts
        effort_colors = {"minimal": "#ff6b6b", "low": "#ffd93d", "medium": "#00ff88"}
        effort_labels = {"minimal": "MINIMAL", "low": "LOW", "medium": "MEDIUM"}
        
        # Convert output mode to API value
        output_mode_value = "extractive_data" if output_mode == "Extractive Data" else "answer_synthesis"
        
        def run_with_retry(client, query, effort, output_mode, max_retries=3):
            """Run query with automatic retry on rate limit."""
            for attempt in range(max_retries):
                try:
                    return client.retrieve_with_trace(query, retrieval_effort=effort, output_mode=output_mode), None
                except Exception as e:
                    error_str = str(e)
                    # Check if it's a rate limit error
                    if "429" in error_str or "TooManyRequests" in error_str:
                        # Try to extract retry-after seconds
                        match = re.search(r'retry after (\d+) seconds', error_str)
                        wait_time = int(match.group(1)) + 5 if match else 60
                        if attempt < max_retries - 1:
                            st.write(f"Rate limited. Waiting {wait_time}s before retry...")
                            time.sleep(wait_time)
                            continue
                    return None, error_str
            return None, "Max retries exceeded"
        
        with st.status("Running comparison across all reasoning levels...", expanded=True) as status:
            for i, effort in enumerate(effort_levels):
                st.write(f"Running with **{effort.upper()}** reasoning effort...")
                trace, error = run_with_retry(client, query, effort, output_mode_value)
                results[effort] = {"trace": trace, "error": error}
            status.update(label="Comparison complete!", state="complete", expanded=False)
        
        st.markdown("---")
        st.markdown('<div class="section-header">Results Comparison</div>', unsafe_allow_html=True)
        
        # Create columns dynamically based on number of effort levels
        cols = st.columns(len(effort_levels))
        
        for i, effort in enumerate(effort_levels):
            with cols[i]:
                color = effort_colors[effort]
                label = effort_labels[effort]
                
                st.markdown(f"""
                <div style="background: linear-gradient(135deg, {color}22, {color}11); 
                            border: 1px solid {color}44; border-radius: 8px; padding: 1rem; margin-bottom: 1rem;">
                    <div style="text-align: center; font-weight: bold; color: {color}; font-size: 1.1rem;">
                        {label}
                    </div>
                </div>
                """, unsafe_allow_html=True)
                
                if results[effort]["error"]:
                    st.error(f"Error: {results[effort]['error']}")
                    continue
                
                trace = results[effort]["trace"]
                
                # Metrics
                st.markdown(f"""
                <div style="background: rgba(255,255,255,0.05); padding: 0.75rem; border-radius: 4px; margin-bottom: 1rem;">
                    <div style="display: flex; justify-content: space-between; margin-bottom: 0.5rem;">
                        <span style="color: rgba(255,255,255,0.7);">Total Time</span>
                        <span style="color: {color}; font-weight: bold;">{trace.total_time_ms:.0f}ms</span>
                    </div>
                    <div style="display: flex; justify-content: space-between; margin-bottom: 0.5rem;">
                        <span style="color: rgba(255,255,255,0.7);">Planning</span>
                        <span style="color: #ffffff;">{trace.query_planning_time_ms:.0f}ms</span>
                    </div>
                    <div style="display: flex; justify-content: space-between; margin-bottom: 0.5rem;">
                        <span style="color: rgba(255,255,255,0.7);">Search</span>
                        <span style="color: #ffffff;">{trace.search_execution_time_ms:.0f}ms</span>
                    </div>
                    <div style="display: flex; justify-content: space-between; margin-bottom: 0.5rem;">
                        <span style="color: rgba(255,255,255,0.7);">Synthesis</span>
                        <span style="color: #ffffff;">{trace.aggregation_time_ms:.0f}ms</span>
                    </div>
                    <div style="display: flex; justify-content: space-between;">
                        <span style="color: rgba(255,255,255,0.7);">Documents</span>
                        <span style="color: #ffffff;">{len(trace.citations)}</span>
                    </div>
                </div>
                """, unsafe_allow_html=True)
                
                # Sources (citations)
                st.markdown(f"**Sources Used:** {len(trace.citations)}", unsafe_allow_html=True)
                if trace.citations:
                    with st.expander("View sources"):
                        for src in trace.citations[:5]:
                            st.markdown(f"- {src.get('title', src.get('chunk_id', 'Unknown'))}")
                
                # Answer/Chunks display based on output mode
                if output_mode_value == "extractive_data":
                    st.markdown("**Extracted Chunks:**")
                    if trace.citations:
                        for i, src in enumerate(trace.citations[:3]):
                            title = src.get('title', src.get('chunk_id', f'Reference {i}'))
                            score = src.get('score', 0)
                            chunk_content = src.get('chunk', '')
                            
                            # Header with title and score
                            st.markdown(f"""
                            <div style="background: rgba(255,255,255,0.03); padding: 0.75rem; border-radius: 4px; 
                                        margin-bottom: 0.25rem; border-left: 2px solid {color};">
                                <div style="display: flex; justify-content: space-between; align-items: center;">
                                    <span style="font-size: 0.9rem; color: {color}; font-weight: bold;">{title}</span>
                                    <span style="font-size: 0.75rem; color: rgba(255,255,255,0.6);">Score: {score:.2f}</span>
                                </div>
                            </div>
                            """, unsafe_allow_html=True)
                            
                            # Show chunk content if available
                            if chunk_content:
                                preview = chunk_content[:400] + "..." if len(chunk_content) > 400 else chunk_content
                                with st.expander(f"View content ({len(chunk_content)} chars)"):
                                    st.markdown(f"""<div style="font-size: 0.85rem; color: #ffffff; white-space: pre-wrap;">{preview}</div>""", unsafe_allow_html=True)
                    else:
                        st.markdown("_No references returned_")
                else:
                    st.markdown("**Answer:**")
                    answer_text = trace.aggregated_response if trace.aggregated_response else "No response generated"
                    
                    # Replace ref_id citations with document names
                    import re
                    def replace_citations_text(text, cites):
                        def replacer(match):
                            ref_id = int(match.group(1))
                            if ref_id < len(cites):
                                doc_name = cites[ref_id].get('title', cites[ref_id].get('chunk_id', f'Source {ref_id}'))
                                return f"[{doc_name}]"
                            return match.group(0)
                        return re.sub(r'\[ref_id:(\d+)\]', replacer, text)
                    
                    answer_text = replace_citations_text(answer_text, trace.citations)
                    
                    st.markdown(f"""
                    <div style="background: rgba(255,255,255,0.03); padding: 1rem; border-radius: 4px; 
                                max-height: 300px; overflow-y: auto; color: #ffffff; font-size: 0.9rem;">
                        {answer_text}
                    </div>
                """, unsafe_allow_html=True)
        
        # Summary comparison
        st.markdown("---")
        st.markdown('<div class="section-header">Summary</div>', unsafe_allow_html=True)
        
        valid_results = {k: v for k, v in results.items() if v["trace"]}
        if len(valid_results) > 1:
            summary_cols = st.columns(4)
            
            # Find fastest/slowest
            times = {k: v["trace"].total_time_ms for k, v in valid_results.items()}
            fastest = min(times, key=times.get)
            slowest = max(times, key=times.get)
            
            with summary_cols[0]:
                st.metric("Fastest", fastest.upper(), f"{times[fastest]:.0f}ms")
            
            with summary_cols[1]:
                st.metric("Slowest", slowest.upper(), f"{times[slowest]:.0f}ms")
            
            with summary_cols[2]:
                time_diff = times[slowest] - times[fastest]
                st.metric("Time Difference", f"{time_diff:.0f}ms", f"{(time_diff/times[fastest]*100):.0f}% slower")
            
            with summary_cols[3]:
                avg_sources = sum(len(v["trace"].citations) for v in valid_results.values()) / len(valid_results)
                st.metric("Avg Sources", f"{avg_sources:.1f}")
        
        st.markdown("""
        <div style="background: rgba(0,120,212,0.1); border-left: 3px solid #0078d4; padding: 1rem; margin-top: 1.5rem; border-radius: 4px;">
            <strong style="color: #0078d4;">Key Insight:</strong>
            <span style="color: #ffffff;">Higher reasoning effort typically produces more nuanced answers using deeper context analysis, but takes longer. 
            Choose based on your use case: <strong>Minimal</strong> for fast lookups, <strong>Medium</strong> for complex analysis.</span>
        </div>
        """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()
