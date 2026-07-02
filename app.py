import streamlit as st
import pandas as pd

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="AI Data Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 AI Data Analytics Dashboard")
st.write("Upload any CSV file and analyze it instantly.")

# ---------------- FILE UPLOAD ----------------

uploaded_file = st.sidebar.file_uploader(
    "Upload CSV File",
    type=["csv"]
)

if uploaded_file is None:
    st.info("👈 Upload a CSV file to begin.")
    st.stop()

df = pd.read_csv(uploaded_file)

# ---------------- DATASET OVERVIEW ----------------

st.header("Dataset Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Rows", df.shape[0])
col2.metric("Columns", df.shape[1])
col3.metric("Missing Values", int(df.isnull().sum().sum()))
col4.metric("Duplicate Rows", int(df.duplicated().sum()))

# ---------------- DATA PREVIEW ----------------

st.header("Dataset Preview")

rows = st.slider(
    "Number of rows",
    5,
    min(100, len(df)),
    10
)

st.dataframe(df.head(rows), use_container_width=True)

# ---------------- FILTER ----------------

st.sidebar.header("Filter Dataset")

filter_column = st.sidebar.selectbox(
    "Choose Column",
    df.columns
)

filtered_df = df.copy()

if df[filter_column].dtype == "object":

    values = st.sidebar.multiselect(
        "Select Values",
        df[filter_column].dropna().unique(),
        default=df[filter_column].dropna().unique()
    )

    filtered_df = df[df[filter_column].isin(values)]

# ---------------- STATISTICS ----------------

st.header("Summary Statistics")

st.dataframe(filtered_df.describe(include="all"))

# ---------------- MISSING VALUES ----------------

st.header("Missing Values")

missing = pd.DataFrame({
    "Column": filtered_df.columns,
    "Missing Values": filtered_df.isnull().sum(),
    "Percentage": (
        filtered_df.isnull().sum() /
        len(filtered_df)
    ) * 100
})

st.dataframe(missing)

# ---------------- NUMERIC COLUMNS ----------------

numeric_columns = filtered_df.select_dtypes(include="number").columns.tolist()

if numeric_columns:

    st.header("Visualizations")

    chart_column = st.selectbox(
        "Select Numeric Column",
        numeric_columns
    )

    chart_type = st.selectbox(
        "Chart Type",
        [
            "Bar Chart",
            "Line Chart",
            "Histogram"
        ]
    )

    if chart_type == "Bar Chart":
        st.bar_chart(filtered_df[chart_column])

    elif chart_type == "Line Chart":
        st.line_chart(filtered_df[chart_column])

    elif chart_type == "Histogram":
        st.bar_chart(
            filtered_df[chart_column].value_counts().sort_index()
        )

# ---------------- CORRELATION ----------------

if len(numeric_columns) >= 2:

    st.header("Correlation Matrix")

    corr = filtered_df[numeric_columns].corr()

    st.dataframe(corr)

# ---------------- COLUMN INFORMATION ----------------

st.header("Column Information")

info = pd.DataFrame({
    "Column": filtered_df.columns,
    "Data Type": filtered_df.dtypes.astype(str),
    "Unique Values": filtered_df.nunique()
})

st.dataframe(info)

# ---------------- DOWNLOAD ----------------

csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    "⬇ Download Filtered Dataset",
    csv,
    "filtered_dataset.csv",
    "text/csv"
)
