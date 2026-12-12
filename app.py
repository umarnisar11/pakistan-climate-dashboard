import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(page_title="Pakistan Climate Dashboard 1940-2025", page_icon="🌡️", layout="wide")

st.markdown("""
<style>
.stApp {background: linear-gradient(160deg,#0b1d2a 0%,#123524 55%,#0b1d2a 100%); color:#f1faee;}
h1 {color:#ffd166 !important; font-size:2.4rem !important;}
h2,h3 {color:#a8dadc !important;}
[data-testid="stMetric"] {background:rgba(255,255,255,.08); padding:18px; border-radius:16px; border:1px solid rgba(255,209,102,.35); box-shadow:0 4px 18px rgba(0,0,0,.35);}
[data-testid="stSidebar"] {background:#0b1d2a;}
[data-testid="stSidebar"] label, [data-testid="stSidebar"] p {color:#ffffff !important;}
[data-testid="stSidebar"] [data-baseweb="select"] * {color:#111111 !important; -webkit-text-fill-color:#111111 !important;}
[data-testid="stSidebar"] input {color:#111111 !important; -webkit-text-fill-color:#111111 !important;}
div[data-baseweb="select"] > div {background:#ffffff !important; color:#111111 !important;}
div[data-baseweb="select"] span {color:#111111 !important; -webkit-text-fill-color:#111111 !important;}
div[data-baseweb="popover"] *, ul[role="listbox"] *, li[role="option"] * {color:#111111 !important; -webkit-text-fill-color:#111111 !important;}
li[role="option"] {background:#ffffff !important; color:#111111 !important;}
[data-testid="stSelectbox"] div[data-baseweb="select"] > div {background:#ffffff !important;}
[data-testid="stSelectbox"] div[data-baseweb="select"] * {color:#111111 !important; -webkit-text-fill-color:#111111 !important;}
[data-baseweb="menu"], [data-baseweb="menu"] *, [data-baseweb="popover"], [data-baseweb="popover"] * {background-color:#ffffff !important; color:#111111 !important; -webkit-text-fill-color:#111111 !important;}
[data-baseweb="menu"] li:hover {background:#ffe8a3 !important;}
[data-testid="stMetricDelta"], [data-testid="stMetricDelta"] * {color:#111111 !important; font-weight:700 !important;}
[data-testid="stMetricLabel"], [data-testid="stMetricLabel"] * {color:#ffd166 !important; font-weight:700 !important;}
[data-testid="stMetricValue"], [data-testid="stMetricValue"] * {color:#ffffff !important; font-weight:800 !important;}
.stTabs [data-baseweb="tab"], .stTabs [data-baseweb="tab"] * {color:#ffffff !important;}

[data-testid="stCaptionContainer"] * {color:#d8f3dc !important;}
.stTabs [data-baseweb="tab"] {font-size:1.05rem; font-weight:600;}
</style>
""", unsafe_allow_html=True)

def style(fig, title, x=None, y=None):
    fig.update_layout(title=title, xaxis_title=x, yaxis_title=y, template="plotly_dark",
                      paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(255,255,255,0.04)",
                      font=dict(size=13,color="#ffffff"), title_font=dict(color="#ffd166",size=16), margin=dict(l=40,r=20,t=55,b=40), hovermode="x unified")
    fig.update_xaxes(showgrid=True, gridcolor="rgba(255,255,255,.25)", color="#ffffff", tickfont=dict(color="#ffffff"), title_font=dict(color="#ffffff"))
    fig.update_yaxes(showgrid=True, gridcolor="rgba(255,255,255,.25)", color="#ffffff", tickfont=dict(color="#ffffff"), title_font=dict(color="#ffffff"))
    return fig

@st.cache_data
def load():
    return (pd.read_csv("pakistan_weather_1940_2025_yearly_summary.csv"),
            pd.read_csv("pakistan_weather_monthly_pattern.csv"),
            pd.read_csv("top_hottest_days.csv"),
            pd.read_csv("top_coldest_days.csv"))

y, m, hot, cold = load()
coords = pd.DataFrame([
 ("Karachi",24.86,67.00),("Lahore",31.55,74.34),("Islamabad",33.72,73.04),("Rawalpindi",33.60,73.04),
 ("Peshawar",34.01,71.58),("Quetta",30.18,66.97),("Multan",30.16,71.52),("Faisalabad",31.45,73.13),
 ("Hyderabad",25.38,68.37),("Sukkur",27.71,68.86),("Bahawalpur",29.40,71.68),("Sialkot",32.49,74.52),
 ("Abbottabad",34.15,73.21),("Gilgit",35.92,74.31),("Skardu",35.30,75.63),("Gwadar",25.12,62.33)],
 columns=["city","lat","lon"])

st.title("🌡️ Pakistan Climate Dashboard — 1940 to 2025")
st.markdown("### Professional Climate Analytics | Heatwaves • Cold Waves • Rainfall • 86 Years of Data")
st.caption("16 cities • 502,592 daily records • Source: Open-Meteo ERA5 archive (Copernicus)")

cities = sorted(y.city.unique())
st.sidebar.header("Dashboard Controls")
city = st.sidebar.selectbox("Select City", cities, index=cities.index("Islamabad"))
compare = st.sidebar.selectbox("Compare With City", ["None"] + cities)
year_range = st.sidebar.slider("Year Range", 1940, 2025, (1940, 2025))
st.sidebar.markdown("---\n**Heatwave day:** 40°C+\n\n**Extreme heat:** 45°C+\n\n**Cold day:** 5°C or below\n\n**Freezing day:** 0°C or below")
d = y[(y.city == city) & (y.year.between(*year_range))].copy()

allc = y[y.year.between(*year_range)].groupby("city").agg(avg_temp=("avg_temp","mean"),heat=("heatwave_days","sum"),rain=("total_rain_mm","mean")).reset_index()
c1,c2,c3,c4 = st.columns(4)
c1.metric("🔥 Hottest City", allc.loc[allc.avg_temp.idxmax(),"city"], f"{allc.avg_temp.max():.1f} °C avg")
c2.metric("❄️ Coldest City", allc.loc[allc.avg_temp.idxmin(),"city"], f"{allc.avg_temp.min():.1f} °C avg")
c3.metric("☀️ Most Heatwave Days", allc.loc[allc.heat.idxmax(),"city"], f"{int(allc.heat.max()):,} days")
c4.metric(f"🌡️ {city} Avg Temp", f"{d.avg_temp.mean():.1f} °C", f"{d.max_temp.max():.1f} °C hottest day")

tab1, tab2, tab3, tab4, tab5 = st.tabs(["📊 Overview", "🔥 Heatwave", "❄️ Cold", "🌧️ Rainfall", "ℹ️ About & Data"])

with tab1:
    st.subheader(f"{city} — Temperature Trend")
    if compare != "None" and compare != city:
        both = y[(y.city.isin([city,compare])) & (y.year.between(*year_range))]
        fig = px.line(both, x="year", y="avg_temp", color="city", markers=True)
    else:
        fig = px.line(d, x="year", y="avg_temp", markers=True, color_discrete_sequence=["#ffd166"])
        fig.add_trace(go.Scatter(x=d.year, y=d.avg_temp.rolling(10,center=True).mean(), name="10-year average", line=dict(color="#e63946",width=3)))
    st.plotly_chart(style(fig, f"Average Temperature — {city}", "Year", "°C"), use_container_width=True)

    dec = d.copy(); dec["decade"] = (dec.year//10*10).astype(str)+"s"
    dec_g = dec.groupby("decade").avg_temp.mean().reset_index()
    fig = px.bar(dec_g, x="decade", y="avg_temp", color="avg_temp", color_continuous_scale="YlOrRd", text_auto=".2f")
    st.plotly_chart(style(fig, f"Decade Comparison — {city} Getting Warmer?", "Decade", "Avg °C"), use_container_width=True)

    base = d[d.year.between(1961,1990)].avg_temp.mean() if len(d[d.year.between(1961,1990)]) else d.avg_temp.mean()
    anom = d.copy(); anom["anomaly"] = anom.avg_temp - base
    anom["type"] = anom.anomaly.apply(lambda x: "Warmer" if x>=0 else "Cooler")
    fig = px.bar(anom, x="year", y="anomaly", color="type", color_discrete_map={"Warmer":"#e63946","Cooler":"#457b9d"})
    st.plotly_chart(style(fig, f"Temperature Anomaly vs 1961–1990 Normal ({base:.1f} °C)", "Year", "Anomaly °C"), use_container_width=True)

    comp = allc.sort_values("avg_temp")
    fig = px.bar(comp, x="avg_temp", y="city", orientation="h", color="avg_temp", color_continuous_scale="YlOrRd", text_auto=".1f")
    st.plotly_chart(style(fig, "City Comparison — Average Temperature", "Avg °C", "City"), use_container_width=True)

with tab2:
    col1,col2 = st.columns(2)
    with col1:
        fig = px.bar(d, x="year", y="heatwave_days", color_discrete_sequence=["#e63946"])
        st.plotly_chart(style(fig, f"Heatwave Days 40°C+ — {city}", "Year", "Days"), use_container_width=True)
    with col2:
        fig = px.bar(d, x="year", y="extreme_heat_days", color_discrete_sequence=["#9d0208"])
        st.plotly_chart(style(fig, f"Extreme Heat Days 45°C+ — {city}", "Year", "Days"), use_container_width=True)
    st.subheader("Top 20 Hottest Days in Pakistan (1940–2025)")
    st.dataframe(hot, use_container_width=True)

with tab3:
    col1,col2 = st.columns(2)
    with col1:
        fig = px.bar(d, x="year", y="cold_days", color_discrete_sequence=["#457b9d"])
        st.plotly_chart(style(fig, f"Cold Days 5°C or Below — {city}", "Year", "Days"), use_container_width=True)
    with col2:
        fig = px.bar(d, x="year", y="freezing_days", color_discrete_sequence=["#90e0ef"])
        st.plotly_chart(style(fig, f"Freezing Days 0°C or Below — {city}", "Year", "Days"), use_container_width=True)
    st.subheader("Top 20 Coldest Days in Pakistan (1940–2025)")
    st.dataframe(cold, use_container_width=True)

with tab4:
    fig = px.bar(d, x="year", y="total_rain_mm", color_discrete_sequence=["#2a9d8f"])
    fig.add_trace(go.Scatter(x=d.year, y=d.total_rain_mm.rolling(10,center=True).mean(), name="10-year average", line=dict(color="#ffd166",width=3)))
    st.plotly_chart(style(fig, f"Yearly Rainfall — {city}", "Year", "Rainfall (mm)"), use_container_width=True)
    mm = m[m.city==city]
    col1,col2 = st.columns(2)
    with col1:
        fig = px.line(mm, x="month", y="avg_temp", markers=True, color_discrete_sequence=["#ffd166"])
        st.plotly_chart(style(fig, f"Monthly Temperature Pattern — {city}", "Month", "Avg °C"), use_container_width=True)
    with col2:
        fig = px.bar(mm, x="month", y="avg_rain", color_discrete_sequence=["#2a9d8f"])
        st.plotly_chart(style(fig, f"Monthly Rainfall Pattern — {city}", "Month", "Avg mm"), use_container_width=True)
    driest = d.nsmallest(5,"total_rain_mm")[["year","total_rain_mm"]]
    wettest = d.nlargest(5,"total_rain_mm")[["year","total_rain_mm"]]
    col1,col2 = st.columns(2)
    with col1:
        st.subheader("Driest Years"); st.dataframe(driest, use_container_width=True)
    with col2:
        st.subheader("Wettest Years"); st.dataframe(wettest, use_container_width=True)

with tab5:
    st.subheader("About This Project")
    st.markdown("""
**Data source:** Open-Meteo ERA5 archive (Copernicus) — daily weather data, 1940–2025, 16 cities, 502,592 records.

**Method:** Python and Pandas for data collection, cleaning and yearly aggregation.
Heatwave day = 40°C+, extreme heat = 45°C+, cold day = 5°C or below, freezing day = 0°C or below.

**Key finding:** Average temperature of these 16 cities was about 22.05°C in the 1940s and about 22.21°C in 2016–2025. Pakistan is slowly getting warmer.
Hottest day in data: Bahawalpur, 29 May 1956 — 51.8°C. Coldest day: Skardu, 3 January 1978 — −28.0°C.

**Tools:** Python, Pandas, Plotly, Streamlit

**Built by:** Umar Nisar — AI & ML Engineer | Data Analyst
[GitHub](https://github.com/umarnisar11) | [LinkedIn](https://linkedin.com/in/umar-nisar-ai) | [Kaggle](https://kaggle.com/umarnisar1)
""")
    st.subheader("Data Table")
    st.dataframe(d, use_container_width=True)
    st.download_button("⬇️ Download Yearly Summary CSV", d.to_csv(index=False), f"{city}_weather_yearly.csv")

st.caption("Built by Umar Nisar — AI & ML Engineer | Data Analyst • Pakistan Climate Dashboard 1940–2025")

st.markdown("<style>[data-testid='stSelectbox'] *{color:#000 !important;-webkit-text-fill-color:#000 !important;}[data-testid='stSelectbox'] div,[data-testid='stSelectbox'] button,[data-testid='stSelectbox'] input{background:#ffffff !important;background-color:#ffffff !important;}[data-testid='stSelectbox'] [data-testid='stWidgetLabel'],[data-testid='stSelectbox'] div:has(>label){background:transparent !important;background-color:transparent !important;}[data-testid='stSelectbox'] label,[data-testid='stSelectbox'] label *{background:transparent !important;background-color:transparent !important;color:#ffffff !important;-webkit-text-fill-color:#ffffff !important;}[data-baseweb='popover'],[data-baseweb='popover'] *,[role='listbox'],[role='listbox'] *,[role='option'],[role='option'] *{background:#ffffff !important;background-color:#ffffff !important;color:#000 !important;-webkit-text-fill-color:#000 !important;}</style>",unsafe_allow_html=True)
