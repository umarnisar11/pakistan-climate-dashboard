# Pakistan Climate Dashboard — 1940 to 2025

86 years of daily weather data for 16 cities of Pakistan, analysed in an interactive Streamlit dashboard.

## Data
- Source: Open-Meteo ERA5 archive (Copernicus)
- Period: 1 January 1940 to 31 December 2025
- Cities: Karachi, Lahore, Islamabad, Rawalpindi, Peshawar, Quetta, Multan, Faisalabad, Hyderabad, Sukkur, Bahawalpur, Sialkot, Abbottabad, Gilgit, Skardu, Gwadar
- Daily records: 502,592 (temperature max/min/mean, rainfall, snowfall, wind speed)

## Dashboard Features
- City selector and year-range slider
- Temperature trend 1940–2025
- Heatwave days (40°C+) and extreme heat days (45°C+)
- Cold days (5°C or below) and freezing days (0°C or below)
- Yearly rainfall chart
- City comparison chart
- Data table with CSV download

## Tools
Python, Pandas, Plotly, Streamlit

## Run Locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Key Finding
Average temperature of these 16 cities was about 22.05°C in the 1940s and about 22.21°C in 2016–2025. Pakistan is slowly getting warmer.

Built by Umar Nisar — AI & ML Engineer | Data Analyst
