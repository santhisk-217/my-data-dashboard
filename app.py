import pandas as pd
import streamlit as st
import plotly.express as px

# --- Page Setup ---
# The st.set_page_config must be the first Streamlit command
st.set_page_config(
    page_title="Video Game Sales Dashboard",
    page_icon="🎮",
    layout="wide"
)

# --- Data Loading and Cleaning ---
@st.cache_data  # This "caches" the data so it doesn't reload every time
def load_data():
    df = pd.read_csv("vgsales.csv") # Make sure this filename matches yours

    # --- Data Cleaning ---
    # 1. Drop missing values (a simple way to start)
    df = df.dropna() 

    # 2. Convert 'Year' to a proper number (it's often a string or float)
    # We use errors='coerce' to turn any bad values (like "N/A") into NaT/NaN
    df['Year'] = pd.to_numeric(df['Year'], errors='coerce')
    df = df.dropna(subset=['Year']) # Drop rows where conversion failed

    # 3. Convert 'Year' from float to integer
    df['Year'] = df['Year'].astype(int)

    return df

df = load_data()

# --- Main App Title ---
st.title("🎮 Interactive Video Game Sales Dashboard")
st.markdown("A deep dive into global video game sales from 1980 to 2020.")

# --- The "Wow" Part: Interactive Filters ---
st.sidebar.header("Filter Your Data") # Filters go in a sidebar

# 1. Filter by Genre
genres = st.sidebar.multiselect(
    "Select Genre(s):",
    options=df['Genre'].unique(),
    default=df['Genre'].unique() # Start with all genres selected
)

# 2. Filter by Publisher
publisher = st.sidebar.selectbox(
    "Select Publisher:",
    options=df['Publisher'].unique()
)

# --- Apply the Filters to the Data ---
# This is the "bridge" between the filters and the charts
df_filtered = df[
    (df['Genre'].isin(genres)) &
    (df['Publisher'] == publisher)
]

# --- Display the Data & Charts ---

# 1. Show some Key Metrics (KPIs)
st.header(f"Sales Data for: {publisher}")
col1, col2, col3 = st.columns(3)
col1.metric("Total Global Sales", f"${df_filtered['Global_Sales'].sum():.2f}M")
col2.metric("Total NA Sales", f"${df_filtered['NA_Sales'].sum():.2f}M")
col3.metric("Total EU Sales", f"${df_filtered['EU_Sales'].sum():.2f}M")

# 2. Show a Bar Chart
st.subheader("Sales Over Time (by Genre)")
fig_sales_over_time = px.bar(
    df_filtered,
    x="Year",
    y="Global_Sales",
    color="Genre",
    title="Global Sales by Year and Genre"
)
st.plotly_chart(fig_sales_over_time, use_container_width=True)

# 3. Show the raw (filtered) data
st.subheader("Filtered Data Table")
st.dataframe(df_filtered)