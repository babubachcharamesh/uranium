import streamlit as st
import pandas as pd
import numpy as np
from PIL import Image
import base64
from io import BytesIO
import time

# Page configuration
st.set_page_config(
    page_title="Uranium Enrichment: The Atomic Journey",
    page_icon="☢️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize Session State for Navigation
if 'active_nav' not in st.session_state:
    st.session_state.active_nav = "⚛️ Overview & Facts"

def sync_nav_sidebar():
    st.session_state.active_nav = st.session_state.sidebar_nav

def sync_nav_main():
    st.session_state.active_nav = st.session_state.main_nav

NAV_LABELS = [
    "⚛️ Overview & Facts",
    "🔬 Isotopes & Physics",
    "⚙️ Enrichment Methods",
    "☢️ Depleted Uranium",
    "⛏️ Mining Impact",
    "📊 Data & Charts",
    "🔗 All References"
]

# Custom CSS for mind-blowing design
custom_css = """
<style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Rajdhani:wght@300;500;700&display=swap');
    
    :root {
        --neon-green: #39ff14;
        --atomic-orange: #ff6b35;
        --radiation-yellow: #fff01f;
        --deep-space: #0a0a0a;
        --uranium-glow: #00ff88;
        --danger-red: #ff0033;
        --cyber-blue: #00d9ff;
    }
    
    .main {
        background: linear-gradient(135deg, #0a0a0a 0%, #1a1a2e 50%, #16213e 100%);
    }
    
    h1, h2, h3 {
        font-family: 'Orbitron', sans-serif !important;
        text-transform: uppercase;
        letter-spacing: 2px;
    }
    
    .title-glow {
        text-shadow: 0 0 10px var(--uranium-glow), 0 0 20px var(--uranium-glow), 0 0 40px var(--uranium-glow);
        animation: pulse 2s ease-in-out infinite;
    }
    
    @keyframes pulse {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.8; }
    }
    
    @keyframes float {
        0%, 100% { transform: translateY(0px); }
        50% { transform: translateY(-10px); }
    }
    
    @keyframes spin-slow {
        from { transform: rotate(0deg); }
        to { transform: rotate(360deg); }
    }
    
    @keyframes glow {
        0%, 100% { box-shadow: 0 0 5px var(--uranium-glow); }
        50% { box-shadow: 0 0 20px var(--uranium-glow), 0 0 40px var(--uranium-glow); }
    }
    
    .float-animation {
        animation: float 3s ease-in-out infinite;
    }
    
    .spin-animation {
        animation: spin-slow 10s linear infinite;
    }
    
    .glow-box {
        animation: glow 2s ease-in-out infinite;
    }
    
    .card {
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 15px;
        padding: 20px;
        margin: 10px 0;
        transition: all 0.3s ease;
    }
    
    .card:hover {
        transform: translateY(-5px);
        box-shadow: 0 10px 30px rgba(57, 255, 20, 0.3);
        border-color: var(--neon-green);
    }
    
    .metric-card {
        background: linear-gradient(135deg, rgba(57, 255, 20, 0.1), rgba(0, 217, 255, 0.1));
        border-left: 4px solid var(--neon-green);
    }
    
    .danger-card {
        background: linear-gradient(135deg, rgba(255, 0, 51, 0.1), rgba(255, 107, 53, 0.1));
        border-left: 4px solid var(--danger-red);
    }
    
    .warning-card {
        background: linear-gradient(135deg, rgba(255, 240, 31, 0.1), rgba(255, 107, 53, 0.1));
        border-left: 4px solid var(--radiation-yellow);
    }
    
    .stButton>button {
        background: linear-gradient(135deg, var(--neon-green), var(--cyber-blue));
        color: black;
        font-family: 'Orbitron', sans-serif;
        font-weight: bold;
        border: none;
        border-radius: 25px;
        padding: 10px 30px;
        transition: all 0.3s ease;
    }
    
    .stButton>button:hover {
        transform: scale(1.05);
        box-shadow: 0 0 20px var(--neon-green);
    }
    
    .reference-link {
        display: inline-block;
        background: rgba(0, 217, 255, 0.2);
        color: var(--cyber-blue);
        padding: 2px 8px;
        border-radius: 12px;
        text-decoration: none;
        font-size: 0.8em;
        margin-left: 5px;
        border: 1px solid var(--cyber-blue);
        transition: all 0.3s ease;
    }
    
    .reference-link:hover {
        background: var(--cyber-blue);
        color: black;
    }
    
    .isotope-bar {
        height: 30px;
        border-radius: 15px;
        overflow: hidden;
        background: rgba(255,255,255,0.1);
        margin: 10px 0;
    }
    
    .u235-fill {
        background: linear-gradient(90deg, var(--danger-red), var(--atomic-orange));
        height: 100%;
        display: flex;
        align-items: center;
        justify-content: center;
        color: white;
        font-weight: bold;
        font-family: 'Orbitron', sans-serif;
    }
    
    .u238-fill {
        background: linear-gradient(90deg, #444, #666);
        height: 100%;
        display: flex;
        align-items: center;
        justify-content: center;
        color: white;
        font-weight: bold;
        font-family: 'Orbitron', sans-serif;
    }
    
    .timeline-item {
        border-left: 3px solid var(--neon-green);
        padding-left: 20px;
        margin: 20px 0;
        position: relative;
    }
    
    .timeline-item::before {
        content: "⚛️";
        position: absolute;
        left: -12px;
        top: 0;
        background: var(--deep-space);
        font-size: 16px;
    }
    
    .enrichment-level {
        background: linear-gradient(135deg, rgba(57, 255, 20, 0.2), rgba(0, 217, 255, 0.2));
        border: 1px solid var(--neon-green);
        border-radius: 10px;
        padding: 15px;
        margin: 10px 0;
        transition: all 0.3s ease;
    }
    
    .enrichment-level:hover {
        transform: scale(1.02);
        box-shadow: 0 0 20px rgba(57, 255, 20, 0.4);
    }
    
    .centrifuge-visual {
        width: 100px;
        height: 100px;
        border: 3px solid var(--neon-green);
        border-radius: 50%;
        position: relative;
        margin: 20px auto;
    }
    
    .centrifuge-inner {
        position: absolute;
        top: 50%;
        left: 50%;
        transform: translate(-50%, -50%);
        width: 80px;
        height: 80px;
        border: 2px solid var(--cyber-blue);
        border-radius: 50%;
        animation: spin-slow 2s linear infinite;
    }
    
    .particle {
        position: absolute;
        width: 8px;
        height: 8px;
        border-radius: 50%;
        top: 50%;
    }
    
    .particle-u235 {
        background: var(--danger-red);
        left: 30%;
        animation: float 1s ease-in-out infinite;
    }
    
    .particle-u238 {
        background: #666;
        right: 30%;
    }
    
    .stRadio [data-testid="stWidgetLabel"] {
        display: none;
    }
    
    .stRadio div[role="radiogroup"] {
        flex-direction: row;
        justify-content: center;
        gap: 10px;
        background: rgba(255, 255, 255, 0.05);
        padding: 10px;
        border-radius: 15px;
    }
    
    .stRadio div[role="radiogroup"] label {
        background: rgba(255, 255, 255, 0.05);
        border-radius: 10px;
        padding: 10px 20px !important;
        font-family: 'Orbitron', sans-serif !important;
        color: white !important;
        border: 1px solid rgba(255, 255, 255, 0.1);
        transition: all 0.3s ease;
    }
    
    .stRadio div[role="radiogroup"] label[data-baseweb="radio"] {
        background: none !important;
        border: none !important;
    }

    /* Target the actual selected state */
    div[data-testid="stMarkdownContainer"] + div[data-testid="stRadio"] label[data-checked="true"] div {
        background: linear-gradient(135deg, var(--neon-green), var(--cyber-blue)) !important;
        color: black !important;
        border-radius: 10px;
        padding: 5px 15px;
    }
    
    .stRadio label:hover {
        border-color: var(--neon-green) !important;
        transform: translateY(-2px);
    }
    
    .footer {
        text-align: center;
        padding: 30px;
        background: rgba(0, 0, 0, 0.5);
        border-top: 1px solid var(--neon-green);
        margin-top: 50px;
    }
    
    .radioactive-symbol {
        font-size: 3em;
        animation: pulse 1.5s ease-in-out infinite;
        display: inline-block;
    }
</style>
"""

st.markdown(custom_css, unsafe_allow_html=True)

# Reference links dictionary
REFERENCES = {
    "DOE_Enrichment": "https://www.energy.gov/ne/articles/uranium-enrichment-explained",
    "WNA_Fuel_Cycle": "https://world-nuclear.org/information-library/nuclear-fuel-cycle/introduction/nuclear-fuel-cycle-overview",
    "NPS_Manhattan": "https://www.nps.gov/mapr/learn/uranium.htm",
    "WNA_Enrichment": "https://world-nuclear.org/information-library/nuclear-fuel-cycle/conversion-enrichment-and-fabrication/uranium-enrichment",
    "WNN_Guide": "https://www.world-nuclear-news.org/articles/the-nuclear-fuel-cycle-a-guide",
    "AHF_Isotope": "https://ahf.nuclearmuseum.org/ahf/history/isotope-separation-methods/",
    "OSTI_Manhattan": "https://www.osti.gov/opennet/manhattan-project-history/Processes/UraniumSeparation/uranium-isotope.html",
    "CSIS_Weapons": "https://www.csis.org/analysis/trump-may-seize-irans-nuclear-stockpile-why-airstrikes-alone-arent-enough",
    "EPA_DU": "https://www.epa.gov/radtown/depleted-uranium",
    "CHE_Health": "https://www.healthandenvironment.org/che-webinars/97023",
    "WNA_Physics": "https://world-nuclear.org/information-library/nuclear-fuel-cycle/introduction/physics-of-nuclear-energy",
    "WNA_DU": "https://world-nuclear.org/information-library/nuclear-fuel-cycle/uranium-resources/uranium-and-depleted-uranium",
    "LibreTexts_Fission": "https://phys.libretexts.org/Bookshelves/University_Physics/University_Physics_(OpenStax)/University_Physics_III_-_Optics_and_Modern_Physics_(OpenStax)/10%3A__Nuclear_Physics/10.06%3A_Fission",
    "Yale_Mining": "https://e360.yale.edu/features/us-uranium-mining-nuclear-power",
    "VA_DU": "https://www.publichealth.va.gov/exposures/depleted_uranium/",
    "EPA_Waste": "https://www.epa.gov/radtown/radioactive-waste-uranium-mining-and-milling"
}

def ref_link(ref_key, text="[Source]"):
    """Generate reference link HTML"""
    if ref_key in REFERENCES:
        return f'<a href="{REFERENCES[ref_key]}" target="_blank" class="reference-link">{text}</a>'
    return ""

# Header Section
st.markdown('<div style="text-align: center; padding: 30px 0;">', unsafe_allow_html=True)
st.markdown('<span class="radioactive-symbol">☢️</span>', unsafe_allow_html=True)
st.markdown('<h1 class="title-glow" style="font-size: 3.5em; color: #39ff14; margin: 20px 0;">URANIUM ENRICHMENT</h1>', unsafe_allow_html=True)
st.markdown('<h2 style="color: #00d9ff; font-weight: 300; letter-spacing: 5px;">THE ATOMIC JOURNEY</h2>', unsafe_allow_html=True)
st.markdown('<p style="color: #888; font-size: 1.2em; font-family: Rajdhani;">From Ore to Reactor: The Science, Technology, and Impact</p>', unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)

# Navigation tabs (Horizontal Radio)
current_index = NAV_LABELS.index(st.session_state.active_nav)
st.radio("Main Nav", NAV_LABELS, index=current_index, horizontal=True, key="main_nav", on_change=sync_nav_main, label_visibility="collapsed")

# Content area
active_tab = st.session_state.active_nav

# Tab 1: Overview
if active_tab == "⚛️ Overview & Facts":
    st.markdown('<div id="overview" class="card">', unsafe_allow_html=True)
    st.markdown('<h2 style="color: #39ff14;">What is Uranium Enrichment?</h2>', unsafe_allow_html=True)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown(f"""
        <p style="font-size: 1.1em; line-height: 1.8; color: #ddd;">
        Uranium enrichment is the process of increasing the concentration of U-235, the fissile isotope of uranium, 
        from its natural abundance of <strong style="color: #ff6b35;">0.7%</strong> to levels suitable for nuclear power 
        generation (3-5%) or weapons (90%+). {ref_link("WNA_Enrichment")}
        </p>
        <p style="font-size: 1.1em; line-height: 1.8; color: #ddd;">
        This process is critical because U-235 is the only naturally occurring isotope capable of sustaining a 
        nuclear chain reaction. {ref_link("WNA_Physics")} The challenge lies in separating isotopes that are 
        chemically identical and differ in mass by only <strong style="color: #00d9ff;">1.27%</strong>.
        </p>
        """, unsafe_allow_html=True)
        
    with col2:
        st.markdown("""
        <div class="centrifuge-visual glow-box">
            <div class="centrifuge-inner">
                <div class="particle particle-u235"></div>
                <div class="particle particle-u238"></div>
            </div>
        </div>
        <p style="text-align: center; color: #888; font-size: 0.9em;">Gas Centrifuge Visualization</p>
        """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Key metrics
    st.markdown('<h3 style="color: #fff01f; margin-top: 30px;">🔑 Key Facts</h3>', unsafe_allow_html=True)
    
    cols = st.columns(4)
    metrics = [
        ("0.7%", "Natural U-235", "Abundance in nature"),
        ("3-5%", "Reactor Grade", "LEU for power plants"),
        ("90%+", "Weapons Grade", "Highly enriched uranium"),
        ("1.6M", "Tonnes DU", "Global depleted stockpiles")
    ]
    
    for i, (value, label, desc) in enumerate(metrics):
        with cols[i]:
            st.markdown(f"""
            <div class="card metric-card" style="text-align: center;">
                <h1 style="color: #39ff14; margin: 0; font-size: 2.5em;">{value}</h1>
                <p style="color: #fff; font-weight: bold; margin: 5px 0;">{label}</p>
                <p style="color: #888; font-size: 0.8em;">{desc}</p>
            </div>
            """, unsafe_allow_html=True)

# Tab 2: Isotopes
elif active_tab == "🔬 Isotopes & Physics":
    st.markdown('<div id="isotopes" class="card">', unsafe_allow_html=True)
    st.markdown('<h2 style="color: #39ff14;">Uranium Isotopes: The Fissile vs. The Fertile</h2>', unsafe_allow_html=True)
    
    st.markdown(f"""
    <p style="font-size: 1.1em; color: #ddd;">
    Natural uranium consists primarily of two isotopes: {ref_link("WNA_DU")}
    </p>
    """, unsafe_allow_html=True)
    
    # Isotope visualization
    st.markdown('<h3 style="color: #00d9ff;">Natural Uranium Composition</h3>', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="isotope-bar">
        <div style="display: flex; width: 100%; height: 100%;">
            <div class="u235-fill" style="width: 0.7%;">U-235 0.7%</div>
            <div class="u238-fill" style="width: 99.3%;">U-238 99.3%</div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="card danger-card">
            <h3 style="color: #ff0033;">⚡ Uranium-235 (U-235)</h3>
            <ul style="color: #ddd; line-height: 1.8;">
                <li><strong>Abundance:</strong> 0.7% in nature</li>
                <li><strong>Property:</strong> Fissile - can sustain chain reaction</li>
                <li><strong>Neutron:</strong> Fissions with thermal (slow) neutrons</li>
                <li><strong>Energy:</strong> ~200 MeV per fission event</li>
                <li><strong>Critical:</strong> Required for nuclear reactors & weapons</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
        
    with col2:
        st.markdown("""
        <div class="card">
            <h3 style="color: #888;">🔘 Uranium-238 (U-238)</h3>
            <ul style="color: #ddd; line-height: 1.8;">
                <li><strong>Abundance:</strong> 99.3% in nature</li>
                <li><strong>Property:</strong> Fertile - not fissile</li>
                <li><strong>Conversion:</strong> Becomes Pu-239 in reactors</li>
                <li><strong>Use:</strong> Depleted uranium applications</li>
                <li><strong>Density:</strong> 1.7x lead (armor, ballast)</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Nuclear fission physics
    st.markdown('<div class="card" style="margin-top: 20px;">', unsafe_allow_html=True)
    st.markdown('<h3 style="color: #fff01f;">⚛️ Nuclear Fission Physics</h3>', unsafe_allow_html=True)
    
    st.markdown(f"""
    <p style="color: #ddd; font-size: 1.1em;">
    When U-235 captures a neutron, it forms an unstable U-236 nucleus that splits into two smaller nuclei 
    (fission fragments) while releasing approximately <strong style="color: #39ff14;">200 MeV of energy</strong> 
    and 2-3 additional neutrons. {ref_link("LibreTexts_Fission")} These neutrons can trigger additional fissions, 
    creating a <strong>chain reaction</strong>. {ref_link("WNA_Physics")}
    </p>
    """, unsafe_allow_html=True)
    
    st.code("""
    Nuclear Fission Reaction:
    
    U-235 + n → Ba-144 + Kr-90 + 2n + ~200 MeV
    
    Chain Reaction:
    1 neutron → 2-3 neutrons → 4-9 neutrons → exponential growth
    (controlled in reactors, uncontrolled in weapons)
    """, language="text")
    
    st.markdown('</div>', unsafe_allow_html=True)

# Tab 3: Enrichment Methods
elif active_tab == "⚙️ Enrichment Methods":
    st.markdown('<div id="enrichment" class="card">', unsafe_allow_html=True)
    st.markdown('<h2 style="color: #39ff14;">⚙️ Enrichment Technologies</h2>', unsafe_allow_html=True)
    
    st.markdown(f"""
    <p style="color: #ddd; font-size: 1.1em;">
    Because U-235 and U-238 are chemically identical, enrichment exploits the slight mass difference (1.27%) 
    through physical processes. {ref_link("AHF_Isotope")} Several methods have been developed over decades:
    </p>
    """, unsafe_allow_html=True)
    
    # Enrichment methods comparison
    methods_data = {
        "Technology": ["Gas Centrifuge", "Gaseous Diffusion", "Laser (SILEX/AVLIS)", "Electromagnetic", "Thermal Diffusion"],
        "Energy (kWh/SWU)": ["40-50", "~2,500", "~20", "~10,000", "~3,000"],
        "Status": ["Current Standard", "Retired (2013)", "Emerging", "Historical", "Historical"],
        "Period": ["1970s-Present", "1940s-2013", "2020s-", "1940s", "1940s"]
    }
    
    df_methods = pd.DataFrame(methods_data)
    st.dataframe(df_methods, use_container_width=True, hide_index=True)
    
    st.markdown(f'<p style="color: #888; font-size: 0.9em;">Source: {ref_link("WNA_Enrichment", "World Nuclear Association")}</p>', unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Detailed method cards
    st.markdown('<h3 style="color: #00d9ff; margin-top: 30px;">Detailed Process Information</h3>', unsafe_allow_html=True)
    
    method_tabs = st.tabs(["🌀 Gas Centrifuge", "💨 Gaseous Diffusion", "🔦 Laser Enrichment", "⚛️ Historical Methods"])
    
    with method_tabs[0]:
        st.markdown(f"""
        <div class="enrichment-level">
            <h3 style="color: #39ff14;">🌀 Gas Centrifuge (Current Standard)</h3>
            <p style="color: #ddd;">
            The gas centrifuge is the only enrichment technology used commercially today. {ref_link("DOE_Enrichment")}
            </p>
            <h4 style="color: #fff01f;">How it Works:</h4>
            <ul style="color: #ddd; line-height: 1.8;">
                <li>UF₆ gas is fed into centrifuge cylinders with rotors 3-5 meters tall</li>
                <li>Rotors spin at <strong>50,000-70,000 rpm</strong> (outer wall velocity: 400-500 m/s) {ref_link("WNA_Enrichment")}</li>
                <li>U-238 concentrates toward the outer wall due to higher mass</li>
                <li>U-235 concentrates near the center</li>
                <li>Thermal gradient creates countercurrent flow for separation</li>
            </ul>
            <h4 style="color: #fff01f;">Advantages:</h4>
            <ul style="color: #ddd;">
                <li>Energy efficient: only <strong>40-50 kWh per SWU</strong></li>
                <li>Modular and scalable design</li>
                <li>Economic at smaller scales (&lt;2 million SWU/year)</li>
            </ul>
            <p style="color: #888;">
            <strong>Current operators:</strong> URENCO (USA, UK, Germany, Netherlands), Centrus Energy (USA), Russian and Chinese facilities {ref_link("WNA_Enrichment")}
            </p>
        </div>
        """, unsafe_allow_html=True)
        
    with method_tabs[1]:
        st.markdown(f"""
        <div class="enrichment-level">
            <h3 style="color: #ff6b35;">💨 Gaseous Diffusion (Historical)</h3>
            <p style="color: #ddd;">
            Gaseous diffusion was the first large-scale enrichment method, used from the 1940s through 2013. {ref_link("DOE_Enrichment")}
            </p>
            <h4 style="color: #fff01f;">How it Worked:</h4>
            <ul style="color: #ddd; line-height: 1.8;">
                <li>UF₆ gas pumped through porous barriers (membranes) {ref_link("OSTI_Manhattan")}</li>
                <li>Lighter U-235 molecules passed through slightly faster than U-238</li>
                <li>Required hundreds of stages to achieve desired enrichment</li>
                <li>Used at the massive K-25 plant at Oak Ridge {ref_link("NPS_Manhattan")}</li>
            </ul>
            <h4 style="color: #ff0033;">Why it was Replaced:</h4>
            <ul style="color: #ddd;">
                <li>Extremely energy-intensive: <strong>~2,500 kWh per SWU</strong> {ref_link("WNA_Enrichment")}</li>
                <li>Required massive facilities and infrastructure</li>
                <li>Last plant closed in 2013 (Paducah, Kentucky)</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
        
    with method_tabs[2]:
        st.markdown(f"""
        <div class="enrichment-level">
            <h3 style="color: #00d9ff;">🔦 Laser Enrichment (Emerging)</h3>
            <p style="color: #ddd;">
            Laser enrichment represents potential third-generation technology with promise of lower energy inputs and capital costs. {ref_link("WNA_Enrichment")}
            </p>
            <h4 style="color: #fff01f;">Types:</h4>
            <ul style="color: #ddd; line-height: 1.8;">
                <li><strong>AVLIS (Atomic Vapor):</strong> Uses lasers to ionize U-235 atoms from uranium metal vapor</li>
                <li><strong>SILEX (Molecular):</strong> Uses lasers to dissociate UF₆ molecules containing U-235 {ref_link("AHF_Isotope")}</li>
            </ul>
            <h4 style="color: #fff01f;">Status:</h4>
            <p style="color: #ddd;">
            Global Laser Enrichment (GLE) is planning commercial demonstration by the mid-2020s, 
            with potential deployment by 2030. {ref_link("WNA_Enrichment")}
            </p>
        </div>
        """, unsafe_allow_html=True)
        
    with method_tabs[3]:
        st.markdown(f"""
        <div class="enrichment-level">
            <h3 style="color: #888;">⚛️ Historical Methods (Manhattan Project Era)</h3>
            
            <h4 style="color: #fff01f;">Electromagnetic Separation (Calutrons):</h4>
            <ul style="color: #ddd; line-height: 1.8;">
                <li>Used in the Manhattan Project's Y-12 plant at Oak Ridge {ref_link("NPS_Manhattan")}</li>
                <li>Separated ions using magnetic fields</li>
                <li>Extremely energy-intensive (~10x diffusion)</li>
                <li>Abandoned after WWII but reappeared in Iraq's clandestine program {ref_link("AHF_Isotope")}</li>
            </ul>
            
            <h4 style="color: #fff01f;">Thermal Diffusion:</h4>
            <ul style="color: #ddd; line-height: 1.8;">
                <li>Used at the S-50 plant (Oak Ridge) {ref_link("OSTI_Manhattan")}</li>
                <li>Exploited temperature gradients in liquid UF₆</li>
                <li>Enriched uranium from 0.7% to 0.9% as a preliminary step</li>
                <li>Operated for less than one year (1945)</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    # SWU Calculator
    st.markdown('<div class="card" style="margin-top: 30px;">', unsafe_allow_html=True)
    st.markdown('<h3 style="color: #39ff14;">📊 Separative Work Units (SWU)</h3>', unsafe_allow_html=True)
    
    st.markdown(f"""
    <p style="color: #ddd;">
    Enrichment plant capacity is measured in <strong>Separative Work Units (SWU)</strong>, indicating the energy 
    input relative to the amount of uranium processed and the degree of enrichment achieved. {ref_link("WNA_Enrichment")}
    </p>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("1 kg LEU (5%)", "7.9 SWU", "At 0.25% tails")
    with col2:
        st.metric("1,000 MWe Reactor", "140,000 SWU/year", "Annual requirement")
    with col3:
        st.metric("Enrichment Cost", "~5%", "Of electricity generation")
    
    st.markdown('</div>', unsafe_allow_html=True)

# Tab 4: Depleted Uranium
elif active_tab == "☢️ Depleted Uranium":
    st.markdown('<div id="depleted-u" class="card">', unsafe_allow_html=True)
    st.markdown('<h2 style="color: #ff6b35;">☢️ Depleted Uranium (DU)</h2>', unsafe_allow_html=True)
    
    st.markdown(f"""
    <p style="color: #ddd; font-size: 1.1em;">
    For every tonne of natural uranium enriched, approximately 130 kg becomes enriched fuel while 
    <strong style="color: #ff6b35;">870 kg becomes depleted uranium</strong> (tails), typically containing 0.22% U-235. {ref_link("WNA_DU")}
    </p>
    """, unsafe_allow_html=True)
    
    # Global stockpiles
    cols = st.columns(2)
    with cols[0]:
        st.markdown("""
        <div class="card danger-card" style="text-align: center;">
            <h1 style="color: #ff0033; font-size: 3em;">1.6M+</h1>
            <p style="color: #fff; font-size: 1.2em;">Tonnes Global Stockpile</p>
            <p style="color: #888;">And growing by 50,000+ tonnes annually</p>
        </div>
        """, unsafe_allow_html=True)
        
    with cols[1]:
        st.markdown("""
        <div class="card warning-card" style="text-align: center;">
            <h1 style="color: #fff01f; font-size: 3em;">0.22%</h1>
            <p style="color: #fff; font-size: 1.2em;">Typical U-235 in DU</p>
            <p style="color: #888;">Down from 0.7% natural abundance</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Applications
    st.markdown('<h3 style="color: #00d9ff; margin-top: 30px;">🔧 Applications of Depleted Uranium</h3>', unsafe_allow_html=True)
    
    app_tabs = st.tabs(["⚡ Nuclear Uses", "🛡️ Military", "⚖️ Industrial", "⚠️ Health Concerns"])
    
    with app_tabs[0]:
        st.markdown(f"""
        <div class="card">
            <h4 style="color: #39ff14;">Nuclear Fuel Applications</h4>
            <ul style="color: #ddd; line-height: 1.8;">
                <li><strong>MOX Fuel:</strong> Mixed with plutonium to create Mixed Oxide fuel for reactors {ref_link("WNA_DU")}</li>
                <li><strong>Fast Reactors:</strong> Potential fuel for future fast neutron reactors</li>
                <li><strong>Breeding Blanket:</strong> Can be converted to fissile Pu-239 in breeder reactors</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
        
    with app_tabs[1]:
        st.markdown(f"""
        <div class="card danger-card">
            <h4 style="color: #ff0033;">🛡️ Military Applications</h4>
            <p style="color: #ddd;">
            DU is used in military applications exploiting its high density (1.7x lead): {ref_link("EPA_DU")} {ref_link("VA_DU")}
            </p>
            <ul style="color: #ddd; line-height: 1.8;">
                <li><strong>Tank Armor:</strong> Dense protective plating (U.S. military) {ref_link("VA_DU")}</li>
                <li><strong>Armor-Piercing Projectiles:</strong> Penetrates conventional armor</li>
                <li><strong>Pyrophoric Effect:</strong> ~30% atomizes and burns to uranium oxide dust upon impact {ref_link("WNA_DU")}</li>
            </ul>
            <p style="color: #ff6b35;">
            <strong>Controversy:</strong> Use in conflict zones has raised health and environmental concerns.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
    with app_tabs[2]:
        st.markdown(f"""
        <div class="card">
            <h4 style="color: #00d9ff;">⚖️ Industrial & Commercial Uses</h4>
            <ul style="color: #ddd; line-height: 1.8;">
                <li><strong>Aircraft Counterweights:</strong> Ballast for airplanes and helicopters {ref_link("WNA_DU")}</li>
                <li><strong>Radiation Shielding:</strong> 5x more effective than lead for gamma radiation</li>
                <li><strong>Yacht Keels:</strong> High-density ballast for sailing vessels</li>
                <li><strong>Oil Exploration:</strong> Drill collars and well logging equipment</li>
                <li><strong>Medical:</strong> Radiation therapy shielding</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
        
    with app_tabs[3]:
        st.markdown(f"""
        <div class="card danger-card">
            <h4 style="color: #ff0033;">⚠️ Health & Environmental Concerns</h4>
            <p style="color: #ddd;">
            Depleted uranium is both a <strong>toxic heavy metal</strong> (chemically similar to lead) and a 
            low-level radioactive material. {ref_link("EPA_DU")} {ref_link("CHE_Health")}
            </p>
            <h4 style="color: #fff01f;">Exposure Pathways:</h4>
            <ul style="color: #ddd; line-height: 1.8;">
                <li><strong>Inhalation:</strong> Breathing dust particles from impact or fire</li>
                <li><strong>Ingestion:</strong> Contaminated food or water {ref_link("EPA_DU")}</li>
                <li><strong>Dermal:</strong> Contact with embedded fragments</li>
                <li><strong>Wound Contamination:</strong> Shrapnel injuries</li>
            </ul>
            <p style="color: #888;">
            The U.S. Environmental Protection Agency and Department of Veterans Affairs monitor DU exposure risks. {ref_link("EPA_DU")} {ref_link("VA_DU")}
            </p>
        </div>
        """, unsafe_allow_html=True)

# Tab 5: Mining
elif active_tab == "⛏️ Mining Impact":
    st.markdown('<div id="mining" class="card">', unsafe_allow_html=True)
    st.markdown('<h2 style="color: #ff6b35;">⛏️ Uranium Mining: Environmental & Social Impact</h2>', unsafe_allow_html=True)
    
    st.markdown(f"""
    <p style="color: #ddd; font-size: 1.1em;">
    Uranium mining has left a significant environmental legacy, particularly affecting Indigenous communities 
    worldwide. {ref_link("Yale_Mining")} {ref_link("CHE_Health")}
    </p>
    """, unsafe_allow_html=True)
    
    # Mining methods
    st.markdown('<h3 style="color: #00d9ff;">Mining Methods</h3>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="card">
            <h4 style="color: #fff01f;">🏗️ Conventional Mining</h4>
            <ul style="color: #ddd; line-height: 1.8;">
                <li>Open-pit or underground extraction</li>
                <li>Produces large quantities of radioactive tailings</li>
                <li>Significant surface disturbance</li>
                <li>Water contamination risks</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
        
    with col2:
        st.markdown(f"""
        <div class="card">
            <h4 style="color: #39ff14;">💧 In-Situ Recovery (ISR)</h4>
            <ul style="color: #ddd; line-height: 1.8;">
                <li>Uranium dissolved underground using solutions</li>
                <li>Pumped to surface for extraction</li>
                <li>Now accounts for <strong>57% of global production</strong> {ref_link("Yale_Mining")}</li>
                <li>Less surface disturbance but groundwater risks</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Environmental legacy
    st.markdown('<h3 style="color: #ff0033; margin-top: 30px;">🌍 Environmental Legacy</h3>', unsafe_allow_html=True)
    
    st.markdown(f"""
    <div class="card danger-card">
        <h4 style="color: #ff0033;">United States - Navajo Nation</h4>
        <ul style="color: #ddd; line-height: 1.8;">
            <li><strong>500-1,000+ abandoned uranium mines</strong> in the Four Corners region, many on Navajo lands {ref_link("Yale_Mining")}</li>
            <li><strong>Church Rock Spill (1979):</strong> 94 million gallons of radioactive waste released into the Rio Puerco 
            - the largest accidental release of radioactive water in U.S. history {ref_link("Yale_Mining")}</li>
            <li>Navajo Nation banned uranium mining on their lands in 2005 {ref_link("CHE_Health")}</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown(f"""
    <div class="card warning-card" style="margin-top: 20px;">
        <h4 style="color: #fff01f;">Health Effects on Communities</h4>
        <ul style="color: #ddd; line-height: 1.8;">
            <li>Increased rates of kidney disease near abandoned mines {ref_link("Yale_Mining")}</li>
            <li>Higher incidence of hypertension and autoimmune disorders</li>
            <li>Cancer and genetic damage from long-term exposure {ref_link("CHE_Health")}</li>
            <li>Symptoms may not appear for decades</li>
            <li>Disproportionate impact on Indigenous communities</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown(f"""
    <div class="card" style="margin-top: 20px;">
        <h4 style="color: #00d9ff;">Global Actions</h4>
        <ul style="color: #ddd; line-height: 1.8;">
            <li><strong>Greenland (2021):</strong> Indigenous Inuit government banned uranium mining due to health concerns {ref_link("Yale_Mining")}</li>
            <li><strong>Alaska:</strong> Proposed mines threaten critical fish populations and Indigenous water supplies {ref_link("CHE_Health")}</li>
            <li><strong>EPA:</strong> Monitoring radioactive waste from uranium mining and milling {ref_link("EPA_Waste")}</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

# Tab 6: Data & Charts
elif active_tab == "📊 Data & Charts":
    st.markdown('<div id="data" class="card">', unsafe_allow_html=True)
    st.markdown('<h2 style="color: #39ff14;">📊 Enrichment Data & Comparisons</h2>', unsafe_allow_html=True)
    
    # Enrichment levels table
    enrichment_data = {
        "Level": ["Natural", "Slightly Enriched", "Low-Enriched (LEU)", "LEU+", "HALEU", "Highly Enriched (HEU)", "Weapons-Grade"],
        "U-235 %": ["0.7%", "0.9-2%", "3-5%", "5-10%", "10-20%", "20-90%", "90%+"],
        "Application": [
            "CANDU reactors",
            "Some research reactors", 
            "Commercial power reactors",
            "Advanced reactors",
            "Small modular reactors",
            "Research/naval propulsion",
            "Nuclear weapons"
        ]
    }
    
    df_enrichment = pd.DataFrame(enrichment_data)
    st.dataframe(df_enrichment, use_container_width=True, hide_index=True)
    
    st.markdown(f'<p style="color: #888; font-size: 0.9em;">Source: {ref_link("WNA_Enrichment", "World Nuclear Association")}</p>', unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Energy comparison chart
    st.markdown('<h3 style="color: #00d9ff; margin-top: 30px;">⚡ Energy Consumption by Enrichment Method</h3>', unsafe_allow_html=True)
    
    energy_data = pd.DataFrame({
        'Method': ['Gas Centrifuge', 'Laser (est.)', 'Gaseous Diffusion', 'Thermal Diffusion', 'Electromagnetic'],
        'kWh_per_SWU': [45, 20, 2500, 3000, 10000]
    })
    
    st.bar_chart(energy_data.set_index('Method'), color="#39ff14")
    
    st.markdown(f"""
    <p style="color: #888; font-size: 0.9em;">
    Gas centrifuge technology is approximately <strong>50x more energy efficient</strong> than gaseous diffusion. {ref_link("WNA_Enrichment")}
    </p>
    """, unsafe_allow_html=True)
    
    # Timeline
    st.markdown('<h3 style="color: #fff01f; margin-top: 30px;">⏱️ Historical Timeline</h3>', unsafe_allow_html=True)
    
    timeline_events = [
        ("1940s", "Manhattan Project", "Electromagnetic, Gaseous Diffusion, Thermal Diffusion methods developed", "NPS_Manhattan"),
        ("1960s", "Gas Centrifuge", "Zipp centrifuge and Zippe-type centrifuge developed", "AHF_Isotope"),
        ("1970s", "Commercial Centrifuge", "URENCO established, commercial gas centrifuge plants operational", "WNA_Enrichment"),
        ("2013", "Diffusion Ends", "Last gaseous diffusion plant (Paducah) closes", "WNA_Enrichment"),
        ("2020s", "Laser Technology", "Global Laser Enrichment planning commercial deployment", "WNA_Enrichment")
    ]
    
    for year, title, desc, ref in timeline_events:
        st.markdown(f"""
        <div class="timeline-item">
            <h4 style="color: #39ff14; margin: 0;">{year} - {title}</h4>
            <p style="color: #ddd; margin: 5px 0;">{desc} {ref_link(ref)}</p>
        </div>
        """, unsafe_allow_html=True)

# Tab 7: All References
elif active_tab == "🔗 All References":
    st.markdown('<div id="references" class="card">', unsafe_allow_html=True)
    st.markdown('<h2 style="color: #39ff14;">🔗 Complete Reference List</h2>', unsafe_allow_html=True)
    
    st.markdown('<p style="color: #ddd;">All information in this webapp is sourced from authoritative institutions. Click any link to verify:</p>', unsafe_allow_html=True)
    
    references_list = [
        ("DOE_Enrichment", "U.S. Department of Energy - Uranium Enrichment Explained", "Official DOE article explaining enrichment processes"),
        ("WNA_Fuel_Cycle", "World Nuclear Association - Nuclear Fuel Cycle Overview", "Comprehensive overview of the nuclear fuel cycle"),
        ("NPS_Manhattan", "National Park Service - Manhattan Project Uranium Enrichment", "Historical information on WWII enrichment methods"),
        ("WNA_Enrichment", "World Nuclear Association - Uranium Enrichment", "Detailed technical information on enrichment technologies"),
        ("WNN_Guide", "World Nuclear News - Nuclear Fuel Cycle Guide", "News and guide to the nuclear fuel cycle"),
        ("AHF_Isotope", "Atomic Heritage Foundation - Isotope Separation Methods", "Historical methods of isotope separation"),
        ("OSTI_Manhattan", "U.S. Department of Energy OSTI - Manhattan Project Uranium Isotope Separation", "Official government documentation"),
        ("CSIS_Weapons", "Center for Strategic and International Studies - Weapons-Grade Uranium", "Analysis of weapons-grade material requirements"),
        ("EPA_DU", "U.S. Environmental Protection Agency - Depleted Uranium", "Official EPA information on DU health effects"),
        ("CHE_Health", "Collaborative on Health and Environment - Uranium Mining Impacts", "Health impacts of uranium mining"),
        ("WNA_Physics", "World Nuclear Association - Physics of Nuclear Energy", "Physics of nuclear fission and chain reactions"),
        ("WNA_DU", "World Nuclear Association - Uranium and Depleted Uranium", "Information on DU production and uses"),
        ("LibreTexts_Fission", "LibreTexts - Nuclear Fission Physics", "Educational resource on nuclear fission physics"),
        ("Yale_Mining", "Yale Environment 360 - Uranium Mining Revival", "Environmental impacts of uranium mining"),
        ("VA_DU", "U.S. Department of Veterans Affairs - Depleted Uranium", "VA information on DU exposure for veterans"),
        ("EPA_Waste", "U.S. Environmental Protection Agency - Radioactive Waste from Uranium Mining", "EPA documentation on mining waste")
    ]
    
    for ref_key, title, desc in references_list:
        url = REFERENCES.get(ref_key, "#")
        st.markdown(f"""
        <div class="card" style="margin: 10px 0; padding: 15px;">
            <h4 style="color: #00d9ff; margin: 0;">{title}</h4>
            <p style="color: #888; margin: 5px 0; font-size: 0.9em;">{desc}</p>
            <a href="{url}" target="_blank" style="color: #39ff14; text-decoration: none; font-size: 0.9em;">
                🔗 {url}
            </a>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)

# Footer
st.markdown("""
<div class="footer">
    <span class="radioactive-symbol">☢️</span>
    <p style="color: #888; margin-top: 20px;">
        <strong style="color: #39ff14;">Uranium Enrichment: The Atomic Journey</strong><br>
        Educational webapp created with Streamlit | Data sourced from authoritative institutions
    </p>
    <p style="color: #555; font-size: 0.8em;">
        All reference links verified and embedded throughout the application.<br>
        For educational purposes only.
    </p>
</div>
""", unsafe_allow_html=True)

# Sidebar with quick navigation
st.sidebar.markdown("""
<h2 style="color: #39ff14; font-family: Orbitron;">☢️ Quick Nav</h2>
<p style="color: #888;">🚀 <strong>Jump to:</strong></p>
""", unsafe_allow_html=True)

sidebar_current_index = NAV_LABELS.index(st.session_state.active_nav)
st.sidebar.radio("Sidebar Nav", NAV_LABELS, index=sidebar_current_index, key="sidebar_nav", on_change=sync_nav_sidebar, label_visibility="collapsed")

st.sidebar.markdown("""
<div style="background: rgba(255,0,51,0.1); border-left: 3px solid #ff0033; padding: 10px; margin-top: 30px; border-radius: 5px;">
    <p style="color: #ff6b35; font-size: 0.9em; margin: 0;">
        <strong>⚠️ Note:</strong><br>
        Uranium enrichment is a sensitive technology subject to international safeguards due to proliferation concerns.
    </p>
</div>
""", unsafe_allow_html=True)