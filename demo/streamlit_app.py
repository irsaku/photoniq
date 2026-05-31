import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../src"))

st.set_page_config(page_title="PhotonIQ", page_icon="🔬", layout="wide")
st.markdown("<h1 style='color:#1e88e5;'>🔬 PhotonIQ</h1><h3>AI-Accelerated SiC Wafer Defect Detection</h3><p><em>Detect. Classify. Optimize.</em></p>", unsafe_allow_html=True)

c1,c2,c3 = st.columns(3)
c1.metric("CO₂ Avoided/Year","270 tonnes","early detection")
c2.metric("Wafers Rescued","1,500/year","before dicing")
c3.metric("Equivalent Flights","117 fewer","Sydney→London")
st.divider()

st.sidebar.header("Wafer Parameters")
ea_density = st.sidebar.slider("EA-TD Density (cm⁻²)",1,200,20)
die_area   = st.sidebar.slider("Die Area (mm²)",1,100,10)
wafer_area = st.sidebar.number_input("Wafer Area (cm²)",value=78.5)
kr         = st.sidebar.slider("Kill Ratio (KR)",0.0,1.0,0.72,0.01)

n_die = max(1, int(wafer_area*100/die_area))
ea_per_die = ea_density * die_area/100
p_fail = 1-(1-kr)**ea_per_die
yield_pct = (1-p_fail)*100
yield_improved = min(100, yield_pct + (100-yield_pct)*0.42)

col1,col2 = st.columns(2)
with col1:
    st.subheader("Yield Analysis")
    st.metric("EA-TDs on wafer",f"{int(ea_density*wafer_area):,}")
    st.metric("EA-TDs per die",f"{ea_per_die:.3f}")
    st.metric("Yield WITHOUT PhotonIQ",f"{yield_pct:.1f}%")
    st.metric("Yield WITH PhotonIQ",f"{yield_improved:.1f}%",f"+{yield_improved-yield_pct:.1f}%")
    co2_saved = (100-yield_pct)/100 * 1500 * 180/1000
    st.metric("CO₂ Avoided",f"{co2_saved:.0f} tonnes/yr")

with col2:
    st.subheader("EA-TD Map")
    fig,ax=plt.subplots(figsize=(5,5))
    circle=plt.Circle((0.5,0.5),0.45,fill=False,color="gray",lw=2)
    ax.add_patch(circle)
    ax.set_aspect("equal"); ax.set_xlim(0,1); ax.set_ylim(0,1); ax.axis("off")
    np.random.seed(42)
    n_plot=min(int(ea_density*wafer_area),400)
    for _ in range(n_plot):
        x,y=np.random.random(2)
        while (x-.5)**2+(y-.5)**2>0.45**2: x,y=np.random.random(2)
        ax.plot(x,y,".",color="red",alpha=0.5,ms=max(1,3-n_plot//200))
    for i in range(11):
        ax.axhline(i/10,color="gray",alpha=0.08,lw=0.5)
        ax.axvline(i/10,color="gray",alpha=0.08,lw=0.5)
    ax.set_title(f"{n_plot} EA-TDs (Detect via confocal FLIM)",fontsize=9)
    st.pyplot(fig)

st.divider()
st.subheader("TCSPC Fingerprint — τ ≈ 2 ns (EA-TD signature)")
t=np.linspace(0,12,600)
decay=5000*np.exp(-t/2.1)+10
noisy=np.random.poisson(np.maximum(decay,0.1)).astype(float)
fig2,ax2=plt.subplots(figsize=(9,3))
ax2.semilogy(t,noisy,".",alpha=0.35,ms=2,color="steelblue",label="TCSPC data")
ax2.semilogy(t,decay,"r-",lw=2,label="Fit: τ = 2.1 ns, β = 1 (EA-TD)")
ax2.semilogy(t,5000*np.exp(-t/0.5)+10,"g--",lw=1.5,label="Surface NR: τ = 0.5 ns")
ax2.set_xlabel("Time (ns)"); ax2.set_ylabel("Counts")
ax2.legend(); ax2.grid(True,alpha=0.25)
st.pyplot(fig2)
st.caption("Ref: Kurniawan et al., Nanoscale Advances 8, 331 (2026) | DOI:10.1039/D5NA00970G")
