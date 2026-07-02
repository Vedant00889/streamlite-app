import streamlit as st
import pandas as pd

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Employee Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

# ---------------- LOAD DATA ----------------
@st.cache_data
def load_data():
    return pd.read_csv("Employee.csv")   # Replace with your dataset path

df = load_data()

# ---------------- TITLE ----------------
st.title("📊 Employee Analytics Dashboard")
st.markdown("### HR Analytics Using Streamlit")

# ---------------- SIDEBAR ----------------x    
st.sidebar.header("Filters")

city = st.sidebar.multiselect(
    "City",
    df["City"].unique(),
    default=df["City"].unique()
)

education = st.sidebar.multiselect(
    "Education",
    df["Education"].unique(),
    default=df["Education"].unique()
)

gender = st.sidebar.multiselect(
    "Gender",
    df["Gender"].unique(),
    default=df["Gender"].unique()
)

filtered = df[
    (df["City"].isin(city)) &
    (df["Education"].isin(education)) &
    (df["Gender"].isin(gender))
]

# ---------------- KPI ----------------
st.subheader("📌 Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Employees", len(filtered))
col2.metric("Average Age", round(filtered["Age"].mean(), 1))
col3.metric("Average Experience", round(filtered["ExperienceInCurrentDomain"].mean(),1))
col4.metric("Leave Rate", f"{filtered['LeaveOrNot'].mean()*100:.1f}%")

st.divider()

# ---------------- DATASET ----------------
st.subheader("Employee Dataset")

st.dataframe(filtered, use_container_width=True)

st.divider()

# ---------------- CHARTS ----------------

col1, col2 = st.columns(2)

with col1:
    st.subheader("Employees by City")
    st.bar_chart(filtered["City"].value_counts())

with col2:
    st.subheader("Employees by Education")
    st.bar_chart(filtered["Education"].value_counts())

col3, col4 = st.columns(2)

with col3:
    st.subheader("Gender Distribution")
    st.bar_chart(filtered["Gender"].value_counts())

with col4:
    st.subheader("Payment Tier")
    st.bar_chart(filtered["PaymentTier"].value_counts())

st.divider()

# ---------------- AGE ----------------
st.subheader("Age Distribution")

st.bar_chart(filtered["Age"].value_counts().sort_index())

# ---------------- EXPERIENCE ----------------
st.subheader("Experience Distribution")

st.bar_chart(filtered["ExperienceInCurrentDomain"].value_counts().sort_index())

# ---------------- LEAVE ----------------
st.subheader("Leave Analysis")

leave = filtered["LeaveOrNot"].value_counts()

leave.index = ["Stayed" if i == 0 else "Left" for i in leave.index]

st.bar_chart(leave)

# ---------------- MISSING VALUES ----------------
st.divider()

st.subheader("Missing Values")

st.dataframe(filtered.isnull().sum().to_frame("Missing Values"))

# ---------------- CORRELATION ----------------
st.divider()

st.subheader("Correlation Matrix")

numeric = filtered.select_dtypes(include="number")

st.dataframe(numeric.corr())

st.line_chart(numeric.corr())

# ---------------- DOWNLOAD ----------------
csv = filtered.to_csv(index=False).encode("utf-8")

st.download_button(
    "⬇ Download Filtered Data",
    csv,
    "Filtered_Employees.csv",
    "text/csv"
)