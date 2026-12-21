import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Titanic Survival Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("Titanic Passenger Survival Analysis")
st.caption("SWYNEX Internship — Task 3: Interactive Dashboard")

st.sidebar.header("Dataset")
uploaded_file = st.sidebar.file_uploader(
    "Upload your cleaned Titanic CSV",
    type=["csv"],
    help="Upload the titanic_cleaned.csv file created in Task 1."
)

if uploaded_file is None:
    st.info("Upload your Task 1 cleaned Titanic CSV using the sidebar to display the dashboard.")
    st.markdown("""
    ### Expected dataset columns
    The dashboard works best with these Titanic fields (column names are matched flexibly):

    - `Survived` — 0 = did not survive, 1 = survived
    - `Sex` — passenger gender
    - `Pclass` — passenger class
    - `Age` — passenger age
    - `Embarked` — embarkation port

    You can also use `Name`, `PassengerId`, and `Fare` if available.
    """)
    st.stop()

try:
    df = pd.read_csv(uploaded_file)
except Exception as exc:
    st.error(f"Could not read the CSV file: {exc}")
    st.stop()

# Normalize column names for flexible matching while retaining original data.
def find_column(possible_names):
    normalized = {str(col).strip().lower().replace(" ", "").replace("_", ""): col for col in df.columns}
    for name in possible_names:
        key = name.strip().lower().replace(" ", "").replace("_", "")
        if key in normalized:
            return normalized[key]
    return None

surv_col = find_column(["Survived", "survival", "is_survived"])
sex_col = find_column(["Sex", "Gender"])
class_col = find_column(["Pclass", "PassengerClass", "Class"])
age_col = find_column(["Age"])
embarked_col = find_column(["Embarked", "EmbarkationPort", "Port"])
passenger_id_col = find_column(["PassengerId", "PassengerID", "Passenger"])
fare_col = find_column(["Fare", "TicketFare"])

if surv_col is None:
    st.error("A survival column was not found. Please include a column named 'Survived' (0 = no, 1 = yes).")
    st.write("Columns found:", list(df.columns))
    st.stop()

# Convert survival values to numeric where possible.
df[surv_col] = pd.to_numeric(df[surv_col], errors="coerce")
df = df.dropna(subset=[surv_col]).copy()
df[surv_col] = df[surv_col].astype(int)
df = df[df[surv_col].isin([0, 1])]

if df.empty:
    st.error("No valid survival values (0 or 1) were found in the uploaded file.")
    st.stop()

# Filters
st.sidebar.header("Interactive filters")
filtered = df.copy()

if sex_col:
    choices = sorted(filtered[sex_col].dropna().astype(str).unique().tolist())
    selected = st.sidebar.multiselect("Gender", choices, default=choices)
    filtered = filtered[filtered[sex_col].astype(str).isin(selected)]

if class_col:
    choices = sorted(filtered[class_col].dropna().astype(str).unique().tolist())
    selected = st.sidebar.multiselect("Passenger class", choices, default=choices)
    filtered = filtered[filtered[class_col].astype(str).isin(selected)]

if embarked_col:
    choices = sorted(filtered[embarked_col].dropna().astype(str).unique().tolist())
    selected = st.sidebar.multiselect("Embarkation port", choices, default=choices)
    filtered = filtered[filtered[embarked_col].astype(str).isin(selected)]

if age_col:
    age_values = pd.to_numeric(filtered[age_col], errors="coerce").dropna()
    if not age_values.empty:
        min_age, max_age = float(age_values.min()), float(age_values.max())
        if min_age < max_age:
            age_range = st.sidebar.slider(
                "Age range",
                min_value=int(min_age),
                max_value=int(max_age),
                value=(int(min_age), int(max_age))
            )
            numeric_age = pd.to_numeric(filtered[age_col], errors="coerce")
            filtered = filtered[numeric_age.between(age_range[0], age_range[1]) | numeric_age.isna()]

if filtered.empty:
    st.warning("No passengers match the selected filters. Adjust the filters in the sidebar.")
    st.stop()

# KPI calculations
total = len(filtered)
survivors = int((filtered[surv_col] == 1).sum())
survival_rate = survivors / total if total else 0
average_age = pd.to_numeric(filtered[age_col], errors="coerce").mean() if age_col else None

c1, c2, c3, c4 = st.columns(4)
c1.metric("Total passengers", f"{total:,}")
c2.metric("Survivors", f"{survivors:,}")
c3.metric("Survival rate", f"{survival_rate:.1%}")
c4.metric("Average age", f"{average_age:.1f}" if pd.notna(average_age) else "N/A")

st.divider()

# Charts
left, right = st.columns(2)

with left:
    st.subheader("Survival distribution")
    survival_counts = filtered[surv_col].map({0: "Did not survive", 1: "Survived"}).value_counts().rename_axis("Outcome").reset_index(name="Passengers")
    fig = px.pie(survival_counts, names="Outcome", values="Passengers", hole=0.48,
                 title="Passenger outcomes")
    st.plotly_chart(fig, use_container_width=True)

with right:
    st.subheader("Survival by gender")
    if sex_col:
        gender_data = filtered.groupby(sex_col, dropna=False)[surv_col].mean().reset_index()
        gender_data[surv_col] = gender_data[surv_col] * 100
        fig = px.bar(gender_data, x=sex_col, y=surv_col, text_auto=".1f",
                     labels={surv_col: "Survival rate (%)", sex_col: "Gender"},
                     title="Survival rate by gender")
        fig.update_yaxes(range=[0, 100])
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("A Sex/Gender column is required for this chart.")

left, right = st.columns(2)

with left:
    st.subheader("Survival by passenger class")
    if class_col:
        class_data = filtered.groupby(class_col, dropna=False)[surv_col].mean().reset_index()
        class_data[surv_col] = class_data[surv_col] * 100
        fig = px.bar(class_data, x=class_col, y=surv_col, text_auto=".1f",
                     labels={surv_col: "Survival rate (%)", class_col: "Passenger class"},
                     title="Survival rate by class")
        fig.update_yaxes(range=[0, 100])
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("A Pclass/PassengerClass column is required for this chart.")

with right:
    st.subheader("Passenger age distribution")
    if age_col:
        age_data = filtered.copy()
        age_data[age_col] = pd.to_numeric(age_data[age_col], errors="coerce")
        age_data = age_data.dropna(subset=[age_col])
        if not age_data.empty:
            fig = px.histogram(age_data, x=age_col, color=surv_col, nbins=20,
                               barmode="overlay", opacity=0.75,
                               labels={surv_col: "Survival (0 = No, 1 = Yes)", age_col: "Age"},
                               title="Age distribution by survival")
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No numeric age values are available.")
    else:
        st.info("An Age column is required for this chart.")

if embarked_col:
    st.subheader("Passenger distribution by embarkation port")
    port_data = filtered[embarked_col].fillna("Unknown").astype(str).value_counts().rename_axis("Port").reset_index(name="Passengers")
    fig = px.bar(port_data, x="Port", y="Passengers", text_auto=True, title="Passengers by embarkation port")
    st.plotly_chart(fig, use_container_width=True)

st.divider()
st.subheader("Filtered passenger data")
st.dataframe(filtered, use_container_width=True, hide_index=True)

csv_data = filtered.to_csv(index=False).encode("utf-8")
st.download_button(
    "Download filtered data as CSV",
    data=csv_data,
    file_name="titanic_filtered_data.csv",
    mime="text/csv"
)

st.caption("Note: Results are calculated from the CSV you upload. No sample or fabricated passenger statistics are included.")
