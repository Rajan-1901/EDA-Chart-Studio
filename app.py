import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from chart_catalog import CHARTS, recommend_charts, category_names

st.set_page_config(page_title="EDA Chart Studio", page_icon="📊", layout="wide")
st.title("📊 EDA Chart Studio")
st.caption("Explore your data, choose the right visualization, and learn when to use it.")

with st.sidebar:
    st.header("Data")
    uploaded = st.file_uploader("Upload a CSV file", type=["csv"])
    use_sample = st.toggle("Use built-in sample dataset", value=uploaded is None)
    st.divider()
    st.markdown("**Quick workflow**")
    st.markdown("1. Load a dataset\n2. Inspect columns and missing values\n3. Get chart suggestions\n4. Build and export a chart")

@st.cache_data
def load_sample():
    return px.data.iris()

if uploaded is not None:
    try:
        df = pd.read_csv(uploaded)
    except Exception as exc:
        st.error(f"Could not read this CSV: {exc}")
        st.stop()
elif use_sample:
    df = load_sample()
else:
    st.info("Upload a CSV or enable the sample dataset to begin.")
    st.stop()

if df.empty:
    st.warning("The dataset has no rows.")
    st.stop()

numeric = df.select_dtypes(include="number").columns.tolist()
categorical = [c for c in df.columns if c not in numeric]
all_cols = df.columns.tolist()

tab_overview, tab_recommend, tab_builder, tab_catalog = st.tabs(
    ["Overview", "Chart recommendations", "Chart builder", "Chart library"]
)

with tab_overview:
    st.subheader("Dataset snapshot")
    a,b,c,d = st.columns(4)
    a.metric("Rows", f"{len(df):,}")
    b.metric("Columns", len(df.columns))
    c.metric("Numeric columns", len(numeric))
    d.metric("Missing cells", f"{int(df.isna().sum().sum()):,}")
    st.dataframe(df.head(20), use_container_width=True)
    left,right = st.columns(2)
    with left:
        st.markdown("**Missing values by column**")
        missing = df.isna().sum().rename("Missing").reset_index(names="Column")
        st.dataframe(missing, use_container_width=True, hide_index=True)
    with right:
        st.markdown("**Column types**")
        types = pd.DataFrame({"Column":df.columns, "Data type":[str(t) for t in df.dtypes]})
        st.dataframe(types, use_container_width=True, hide_index=True)
    if numeric:
        st.markdown("**Numeric summary**")
        st.dataframe(df[numeric].describe().T, use_container_width=True)

with tab_recommend:
    st.subheader("What are you trying to understand?")
    goal = st.selectbox("Choose an analysis goal", [
        "Compare categories", "Understand a distribution", "Explore a relationship",
        "Show change over time", "Show part-to-whole", "Explore many variables",
        "Inspect model/statistical diagnostics", "Explore geographic data",
        "Show flow between stages"
    ])
    suggestions = recommend_charts(goal, numeric, categorical)
    st.markdown("### Suggested charts")
    for item in suggestions:
        with st.container(border=True):
            st.markdown(f"**{item['name']}** · {item['category']}")
            st.write(item["why"])
            st.caption("Avoid when: " + item["avoid"])

with tab_builder:
    st.subheader("Build a chart")
    chart_types = [
        "Bar", "Grouped bar", "Stacked bar", "Histogram", "Box", "Violin",
        "Scatter", "Bubble", "Line", "Area", "Pie", "Donut", "Treemap",
        "Heatmap", "Scatter matrix", "Strip", "ECDF", "Funnel", "Radar"
    ]
    chart_type = st.selectbox("Chart type", chart_types)
    col1,col2,col3 = st.columns(3)
    x = col1.selectbox("X / category", all_cols, index=0)
    y_options = numeric or all_cols
    y = col2.selectbox("Y / value", y_options, index=0)
    color = col3.selectbox("Color / group (optional)", ["None"] + all_cols)
    color_arg = None if color == "None" else color
    title = st.text_input("Chart title", f"{chart_type} of {y}")
    try:
        if chart_type == "Bar":
            fig = px.bar(df, x=x, y=y, color=color_arg, title=title)
        elif chart_type == "Grouped bar":
            fig = px.bar(df, x=x, y=y, color=color_arg, barmode="group", title=title)
        elif chart_type == "Stacked bar":
            fig = px.bar(df, x=x, y=y, color=color_arg, barmode="stack", title=title)
        elif chart_type == "Histogram":
            fig = px.histogram(df, x=y, color=color_arg, title=title)
        elif chart_type == "Box":
            fig = px.box(df, x=x if x in categorical else None, y=y, color=color_arg, title=title)
        elif chart_type == "Violin":
            fig = px.violin(df, x=x if x in categorical else None, y=y, color=color_arg, box=True, points="all", title=title)
        elif chart_type == "Scatter":
            fig = px.scatter(df, x=x, y=y, color=color_arg, title=title)
        elif chart_type == "Bubble":
            size_col = st.selectbox("Bubble size column", numeric or [y])
            fig = px.scatter(df, x=x, y=y, size=size_col, color=color_arg, title=title)
        elif chart_type == "Line":
            fig = px.line(df, x=x, y=y, color=color_arg, markers=True, title=title)
        elif chart_type == "Area":
            fig = px.area(df, x=x, y=y, color=color_arg, title=title)
        elif chart_type == "Pie":
            fig = px.pie(df, names=x, values=y, title=title)
        elif chart_type == "Donut":
            fig = px.pie(df, names=x, values=y, hole=.45, title=title)
        elif chart_type == "Treemap":
            fig = px.treemap(df, path=[x], values=y, color=color_arg, title=title)
        elif chart_type == "Heatmap":
            corr = df[numeric].corr(numeric_only=True)
            fig = px.imshow(corr, text_auto=".2f", color_continuous_scale="RdBu_r", title="Correlation heatmap")
        elif chart_type == "Scatter matrix":
            cols = st.multiselect("Numeric columns for matrix", numeric, default=numeric[:min(4,len(numeric))])
            if len(cols) < 2:
                st.info("Select at least two numeric columns.")
                st.stop()
            fig = px.scatter_matrix(df, dimensions=cols, color=color_arg, title=title)
        elif chart_type == "Strip":
            fig = px.strip(df, x=x if x in categorical else None, y=y, color=color_arg, title=title)
        elif chart_type == "ECDF":
            fig = px.ecdf(df, x=y, color=color_arg, title=title)
        elif chart_type == "Funnel":
            fig = px.funnel(df, x=y, y=x, color=color_arg, title=title)
        else:  # Radar
            if len(numeric) < 3:
                st.info("Radar charts need at least three numeric columns.")
                st.stop()
            radar_cols = st.multiselect("Radar dimensions", numeric, default=numeric[:min(5,len(numeric))])
            if len(radar_cols) < 3:
                st.info("Select at least three dimensions.")
                st.stop()
            means = df[radar_cols].mean()
            fig = go.Figure(go.Scatterpolar(r=means.tolist(), theta=radar_cols, fill="toself"))
            fig.update_layout(title=title, polar=dict(radialaxis=dict(visible=True)))
        fig.update_layout(template="plotly_white", height=560)
        st.plotly_chart(fig, use_container_width=True)
        st.download_button("Download chart as HTML", fig.to_html(full_html=True, include_plotlyjs="cdn"),
                           file_name="eda_chart.html", mime="text/html")
    except Exception as exc:
        st.error(f"Unable to create this chart with the selected columns: {exc}")

with tab_catalog:
    st.subheader("Chart reference library")
    selected_category = st.selectbox("Filter by category", ["All"] + category_names())
    search = st.text_input("Search chart names or descriptions")
    filtered = [c for c in CHARTS if (selected_category == "All" or c["category"] == selected_category)
                and search.lower() in (c["name"] + " " + c["what"] + " " + c["when"]).lower()]
    st.caption(f"Showing {len(filtered)} chart entries")
    for item in filtered:
        with st.expander(f"{item['name']} · {item['category']}"):
            st.write(item["what"])
            st.markdown(f"**When to use:** {item['when']}")
            st.markdown(f"**Avoid when:** {item['avoid']}")
            st.markdown(f"**Example applications:** {item['applications']}")
