
import streamlit as st
import pandas as pd
import plotly.express as px

# ---------------- PAGE SETTINGS ----------------

st.set_page_config(
    page_title="Indian Food Analytics",
    page_icon="🍽️",
    layout="wide"
)

# ---------------- THEME COLORS ----------------

PURPLE = "#6C4AB6"
DARK_PURPLE = "#251747"
LIGHT_PURPLE = "#F2EEFA"
LAVENDER = "#E5DDF5"
BLUE = "#6688CC"
WHITE = "#FFFFFF"
TEXT = "#30264A"

CHART_COLORS = [
    "#6C4AB6",
    "#8E75CC",
    "#6688CC",
    "#A99ADB",
    "#B7C9E8",
    "#C8B8E8"
]

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

.stApp {
    background-color: #F5F2FA;
    color: #30264A;
}

/* Main content */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #251747;
}

[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}

[data-testid="stSidebar"] .stMultiSelect div {
    color: #30264A !important;
}

/* Main heading */
.main-title {
    color: #251747;
    font-size: 38px;
    font-weight: 800;
    margin-bottom: 5px;
}

.subtitle {
    color: #77708A;
    font-size: 16px;
    margin-bottom: 25px;
}

/* Section headings */
.section-title {
    color: #38245F;
    font-size: 23px;
    font-weight: 700;
    margin-top: 25px;
    margin-bottom: 15px;
}

/* KPI cards */
div[data-testid="stMetric"] {
    background-color: #FFFFFF;
    border: 1px solid #E5DDF5;
    border-left: 5px solid #6C4AB6;
    padding: 18px;
    border-radius: 12px;
    box-shadow: 0 3px 12px rgba(50, 30, 90, 0.06);
}

div[data-testid="stMetricLabel"] {
    color: #77708A;
    font-size: 14px;
}

div[data-testid="stMetricValue"] {
    color: #38245F;
    font-weight: 800;
}

/* Chart containers */
div[data-testid="stPlotlyChart"] {
    background-color: #FFFFFF;
    padding: 12px;
    border: 1px solid #E8E1F2;
    border-radius: 12px;
}

/* Info boxes */
div[data-testid="stAlert"] {
    border-radius: 10px;
}

/* Divider */
hr {
    border-color: #E0D8EF;
}

</style>
""", unsafe_allow_html=True)


# ---------------- LOAD DATA ----------------

@st.cache_data
def load_data():

    df = pd.read_csv("indian_food.csv")

    # Clean column values
    df.columns = df.columns.str.strip()

    # Handle missing values
    df["region"] = df["region"].fillna("Unknown")

    df["prep_time"] = pd.to_numeric(
        df["prep_time"], errors="coerce"
    )

    df["cook_time"] = pd.to_numeric(
        df["cook_time"], errors="coerce"
    )

    # Replace invalid negative times
    df.loc[df["prep_time"] < 0, "prep_time"] = None
    df.loc[df["cook_time"] < 0, "cook_time"] = None

    df["prep_time"] = df["prep_time"].fillna(
        df["prep_time"].median()
    )

    df["cook_time"] = df["cook_time"].fillna(
        df["cook_time"].median()
    )

    # Handle unknown flavor profiles
    df["flavor_profile"] = (
        df["flavor_profile"]
        .fillna("Unknown")
        .astype(str)
        .replace("-1", "Unknown")
    )

    return df


try:
    df = load_data()

except FileNotFoundError:
    st.error(
        "indian_food.csv file nahi mili. "
        "Please app.py aur CSV file ko same folder mein rakhein."
    )
    st.stop()


# ---------------- SIDEBAR ----------------

st.sidebar.markdown(
    "<h1 style='text-align:center;'>🍽️ Food Analytics</h1>",
    unsafe_allow_html=True
)

st.sidebar.markdown("---")

st.sidebar.markdown("### Dashboard Filters")

diet_options = sorted(df["diet"].dropna().unique())
course_options = sorted(df["course"].dropna().unique())
region_options = sorted(df["region"].dropna().unique())

selected_diet = st.sidebar.multiselect(
    "Select Diet",
    diet_options,
    default=diet_options
)

selected_course = st.sidebar.multiselect(
    "Select Course",
    course_options,
    default=course_options
)

selected_region = st.sidebar.multiselect(
    "Select Region",
    region_options,
    default=region_options
)

st.sidebar.markdown("---")

st.sidebar.markdown(
    "### About Dashboard"
)

st.sidebar.write(
    "This dashboard explores Indian food data, "
    "including food categories, diet types, "
    "flavors and cooking times."
)

st.sidebar.markdown("---")

st.sidebar.caption("Indian Food Analytics | EDA Project")


# ---------------- FILTER DATA ----------------

filtered_df = df[
    (df["diet"].isin(selected_diet)) &
    (df["course"].isin(selected_course)) &
    (df["region"].isin(selected_region))
]


# ---------------- MAIN HEADER ----------------

st.markdown(
    '<div class="main-title">Indian Food Analytics</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Exploring the Rich Diversity of Indian Cuisine'
    '</div>',
    unsafe_allow_html=True
)

st.divider()


# ---------------- CHECK FILTER ----------------

if filtered_df.empty:

    st.warning("No data found. Please change your filters.")
    st.stop()


# ---------------- KPI SECTION ----------------

st.markdown(
    '<div class="section-title">Dashboard Overview</div>',
    unsafe_allow_html=True
)

total_food = len(filtered_df)

vegetarian_count = (
    filtered_df["diet"].str.lower() == "vegetarian"
).sum()

avg_prep = filtered_df["prep_time"].mean()
avg_cook = filtered_df["cook_time"].mean()

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Total Food Items",
        total_food
    )

with col2:
    st.metric(
        "Vegetarian Foods",
        int(vegetarian_count)
    )

with col3:
    st.metric(
        "Avg Preparation Time",
        f"{avg_prep:.1f} min"
    )

with col4:
    st.metric(
        "Avg Cooking Time",
        f"{avg_cook:.1f} min"
    )


st.divider()


# ---------------- CHART 1: COURSE ----------------

st.markdown(
    '<div class="section-title">Food Category Analysis</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)

with col1:

    course_data = (
        filtered_df["course"]
        .value_counts()
        .reset_index()
    )

    course_data.columns = ["Course", "Count"]

    fig1 = px.bar(
        course_data,
        x="Course",
        y="Count",
        color="Course",
        color_discrete_sequence=CHART_COLORS,
        title="Food Items by Course",
        text="Count"
    )

    fig1.update_layout(
        template="plotly_white",
        showlegend=False,
        title_font_color=TEXT,
        font_color=TEXT,
        plot_bgcolor=WHITE,
        paper_bgcolor=WHITE,
        margin=dict(l=20, r=20, t=60, b=20)
    )

    fig1.update_traces(
        textposition="outside",
        marker_line_width=0
    )

    st.plotly_chart(fig1, use_container_width=True)


# ---------------- CHART 2: DIET ----------------

with col2:

    diet_data = (
        filtered_df["diet"]
        .value_counts()
        .reset_index()
    )

    diet_data.columns = ["Diet", "Count"]

    fig2 = px.pie(
        diet_data,
        names="Diet",
        values="Count",
        hole=0.55,
        title="Vegetarian vs Non-Vegetarian",
        color_discrete_sequence=CHART_COLORS
    )

    fig2.update_layout(
        template="plotly_white",
        title_font_color=TEXT,
        font_color=TEXT,
        paper_bgcolor=WHITE,
        margin=dict(l=20, r=20, t=60, b=20)
    )

    fig2.update_traces(
        textinfo="percent+label",
        marker=dict(line=dict(color=WHITE, width=3))
    )

    st.plotly_chart(fig2, use_container_width=True)


# ---------------- CHART 3: FLAVOR ----------------

col1, col2 = st.columns(2)

with col1:

    flavor_data = (
        filtered_df["flavor_profile"]
        .value_counts()
        .reset_index()
    )

    flavor_data.columns = ["Flavor", "Count"]

    fig3 = px.bar(
        flavor_data,
        x="Flavor",
        y="Count",
        color="Flavor",
        color_discrete_sequence=CHART_COLORS,
        title="Most Common Flavor Profiles",
        text="Count"
    )

    fig3.update_layout(
        template="plotly_white",
        showlegend=False,
        title_font_color=TEXT,
        font_color=TEXT,
        paper_bgcolor=WHITE,
        margin=dict(l=20, r=20, t=60, b=20)
    )

    fig3.update_traces(
        textposition="outside"
    )

    st.plotly_chart(fig3, use_container_width=True)


# ---------------- CHART 4: COOKING TIME ----------------

with col2:

    cooking_data = (
        filtered_df.groupby("course", as_index=False)["cook_time"]
        .mean()
        .sort_values("cook_time", ascending=False)
    )

    fig4 = px.bar(
        cooking_data,
        x="course",
        y="cook_time",
        color="course",
        color_discrete_sequence=CHART_COLORS,
        title="Average Cooking Time by Course",
        labels={
            "course": "Course",
            "cook_time": "Average Cooking Time (Minutes)"
        },
        text_auto=".1f"
    )

    fig4.update_layout(
        template="plotly_white",
        showlegend=False,
        title_font_color=TEXT,
        font_color=TEXT,
        paper_bgcolor=WHITE,
        margin=dict(l=20, r=20, t=60, b=20)
    )

    st.plotly_chart(fig4, use_container_width=True)


# ---------------- CHART 5: PREP VS COOK ----------------

st.markdown(
    '<div class="section-title">Time Analysis</div>',
    unsafe_allow_html=True
)

fig5 = px.scatter(
    filtered_df,
    x="prep_time",
    y="cook_time",
    color="diet",
    hover_name="name",
    color_discrete_sequence=[PURPLE, BLUE],
    title="Preparation Time vs Cooking Time",
    labels={
        "prep_time": "Preparation Time (Minutes)",
        "cook_time": "Cooking Time (Minutes)"
    }
)

fig5.update_layout(
    template="plotly_white",
    title_font_color=TEXT,
    font_color=TEXT,
    paper_bgcolor=WHITE,
    margin=dict(l=20, r=20, t=60, b=20)
)

st.plotly_chart(fig5, use_container_width=True)


# ---------------- KEY FINDINGS ----------------

st.divider()

st.markdown(
    '<div class="section-title">Key Findings</div>',
    unsafe_allow_html=True
)

top_course = filtered_df["course"].mode()

top_flavor = filtered_df["flavor_profile"].mode()

if not top_course.empty and not top_flavor.empty:

    st.info(
        f"Most common course: **{top_course.iloc[0]}**"
    )

    st.info(
        f"Most common flavor: **{top_flavor.iloc[0]}**"
    )

    st.info(
        f"Average preparation time: **{avg_prep:.1f} minutes**"
    )

    st.info(
        f"Average cooking time: **{avg_cook:.1f} minutes**"
    )


# ---------------- RAW DATA ----------------

st.divider()

with st.expander("View Dataset"):

    st.write("Filtered Dataset")
    st.dataframe(
        filtered_df,
        use_container_width=True
    )

    st.write("Dataset Shape")
    st.write(filtered_df.shape)


# ---------------- FOOTER ----------------

st.markdown("---")

st.markdown(
    """
    <div style="
        text-align:center;
        color:#77708A;
        padding:15px;
    ">
        Indian Food Analytics Dashboard
        <br>
        <small>Exploring Indian Cuisine Through Data</small>
    </div>
    """,
    unsafe_allow_html=True
)
