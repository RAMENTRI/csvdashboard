import streamlit as st
import pandas as pd
import plotly.express as px
import io

# Set page configuration
st.set_page_config(
    page_title="Verdant CSV Analyzer",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Premium Green & White Custom CSS
st.markdown("""
<style>
    /* Import modern Google font */
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700&display=swap');
    
    /* Core styles */
    html, body, [data-testid="stAppViewContainer"] {
        font-family: 'Outfit', sans-serif;
        background-color: #FFFFFF;
        color: #1B5E20;
    }
    
    /* Header decoration */
    .header-container {
        background: linear-gradient(135deg, #1B5E20 0%, #2E7D32 100%);
        padding: 2.5rem 2rem;
        border-radius: 16px;
        margin-bottom: 2rem;
        color: #FFFFFF;
        box-shadow: 0 8px 24px rgba(46, 125, 50, 0.15);
        position: relative;
        overflow: hidden;
    }
    
    .header-container::after {
        content: '';
        position: absolute;
        top: -50%;
        right: -10%;
        width: 300px;
        height: 300px;
        background: rgba(255, 255, 255, 0.05);
        border-radius: 50%;
        pointer-events: none;
    }

    .header-title {
        font-size: 2.5rem;
        font-weight: 700;
        margin: 0;
        letter-spacing: -0.5px;
    }

    .header-subtitle {
        font-size: 1.1rem;
        opacity: 0.9;
        margin-top: 0.5rem;
        font-weight: 300;
    }

    /* Sidebar customization */
    [data-testid="stSidebar"] {
        background-color: #F1F8E9 !important;
        border-right: 1px solid #C8E6C9;
    }
    [data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3 {
        color: #1B5E20 !important;
    }
    
    /* Card Styles for Metrics */
    .metric-card {
        background-color: #FFFFFF;
        border: 1px solid #E8F5E9;
        border-left: 6px solid #2E7D32;
        border-radius: 12px;
        padding: 1.5rem;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.03);
        transition: all 0.3s ease;
        margin-bottom: 1rem;
    }
    
    .metric-card:hover {
        transform: translateY(-3px);
        box-shadow: 0 8px 20px rgba(46, 125, 50, 0.08);
        border-left-color: #1B5E20;
    }
    
    .metric-title {
        font-size: 0.9rem;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        color: #558B2F;
        font-weight: 600;
        margin-bottom: 0.25rem;
    }
    
    .metric-value {
        font-size: 1.8rem;
        font-weight: 700;
        color: #1B5E20;
    }
    
    .metric-desc {
        font-size: 0.8rem;
        color: #757575;
        margin-top: 0.25rem;
    }

    /* Tab redesign */
    .stTabs [data-baseweb="tab-list"] {
        gap: 12px;
        border-bottom: 2px solid #E8F5E9;
    }
    
    .stTabs [data-baseweb="tab"] {
        height: 48px;
        background-color: #F1F8E9;
        border-radius: 8px 8px 0px 0px;
        color: #2E7D32;
        font-weight: 600;
        padding: 10px 24px;
        border: 1px solid #E8F5E9;
        border-bottom: none;
        transition: all 0.2s ease;
    }
    
    .stTabs [data-baseweb="tab"]:hover {
        background-color: #E8F5E9;
        color: #1B5E20;
    }
    
    .stTabs [aria-selected="true"] {
        background-color: #2E7D32 !important;
        color: #FFFFFF !important;
        border-color: #2E7D32 !important;
    }
    
    /* File Uploader styling */
    [data-testid="stFileUploader"] {
        border: 2px dashed #81C784;
        border-radius: 16px;
        background-color: #F9FBE7;
        padding: 1.5rem;
        transition: all 0.3s ease;
    }
    
    [data-testid="stFileUploader"]:hover {
        border-color: #2E7D32;
        background-color: #F1F8E9;
    }
    
    /* Styled status boxes */
    .status-box {
        background-color: #E8F5E9;
        border: 1px solid #C8E6C9;
        border-radius: 8px;
        padding: 1rem;
        margin-bottom: 1.5rem;
        color: #1B5E20;
    }
    
    /* Custom buttons */
    div.stButton > button {
        background-color: #2E7D32;
        color: white;
        border-radius: 8px;
        border: none;
        padding: 0.5rem 1.5rem;
        font-weight: 600;
        transition: all 0.2s ease;
    }
    div.stButton > button:hover {
        background-color: #1B5E20;
        color: white;
        box-shadow: 0 4px 12px rgba(46, 125, 50, 0.2);
    }
</style>
""", unsafe_allow_html=True)

# App Header
st.markdown("""
<div class="header-container">
    <div class="header-title">🌱 Verdant CSV Analyzer</div>
    <div class="header-subtitle">Upload any CSV file for instant cleaning, profiling, and rich dynamic visualizations.</div>
</div>
""", unsafe_allow_html=True)

# File Upload Section
uploaded_file = st.file_uploader(
    label="Upload CSV File",
    type=["csv"],
    help="Drag and drop your .csv file here. Size limit 200MB."
)

if uploaded_file is not None:
    # Read the CSV with Pandas
    try:
        # Use StringIO to avoid copying binary buffer repeatedly
        raw_bytes = uploaded_file.getvalue()
        df_raw = pd.read_csv(io.BytesIO(raw_bytes))
        
        # Create a copy for processing
        df = df_raw.copy()
        
        # ----------------- DATA CLEANING & PROCESSING -----------------
        cleaning_report = []
        
        # Drop completely empty rows and columns
        initial_shape = df.shape
        df.dropna(how='all', inplace=True)
        df.dropna(how='all', axis=1, inplace=True)
        post_dropna_shape = df.shape
        
        rows_dropped = initial_shape[0] - post_dropna_shape[0]
        cols_dropped = initial_shape[1] - post_dropna_shape[1]
        
        if rows_dropped > 0:
            cleaning_report.append(f"Dropped {rows_dropped} completely empty rows.")
        if cols_dropped > 0:
            cleaning_report.append(f"Dropped {cols_dropped} completely empty columns.")
            
        # Detect and handle missing values per column automatically
        missing_numeric_filled = 0
        missing_categorical_filled = 0
        missing_datetime_filled = 0
        
        # We will also attempt to auto-detect and convert Date/Time columns
        date_converted_cols = []
        
        for col in df.columns:
            # Try to identify if column could be date/time
            is_date_like = False
            col_lower = col.lower()
            date_keywords = ["date", "time", "timestamp", "year", "month", "day"]
            
            # If string type, check contents or name
            if df[col].dtype == 'object':
                # Check column name
                if any(kw in col_lower for kw in date_keywords):
                    is_date_like = True
                else:
                    # Check sample of values
                    sample = df[col].dropna().head(10).astype(str)
                    if len(sample) > 0:
                        try:
                            # Try converting sample to datetime
                            parsed = pd.to_datetime(sample, errors='coerce')
                            # If most of the sample parsed successfully, treat as date
                            if parsed.notna().sum() / len(sample) >= 0.8:
                                is_date_like = True
                        except Exception:
                            pass
            
            if is_date_like:
                try:
                    df[col] = pd.to_datetime(df[col], errors='coerce')
                    date_converted_cols.append(col)
                except Exception:
                    pass
            
            # Count NaNs in this column
            num_nans = df[col].isna().sum()
            
            if num_nans > 0:
                if pd.api.types.is_numeric_dtype(df[col]):
                    # Fill numeric with median
                    median_val = df[col].median()
                    df[col].fillna(median_val, inplace=True)
                    missing_numeric_filled += num_nans
                elif pd.api.types.is_datetime64_any_dtype(df[col]):
                    # Fill datetime with ffill then bfill
                    df[col].fillna(method='ffill', inplace=True)
                    df[col].fillna(method='bfill', inplace=True)
                    # Any remaining NaNs (if all were NaN)
                    if df[col].isna().sum() > 0:
                        df[col].fillna(pd.Timestamp.now(), inplace=True)
                    missing_datetime_filled += num_nans
                else:
                    # Fill categorical/object with 'Unknown'
                    df[col].fillna("Unknown", inplace=True)
                    missing_categorical_filled += num_nans
                    
        total_missing_filled = missing_numeric_filled + missing_categorical_filled + missing_datetime_filled
        
        if missing_numeric_filled > 0:
            cleaning_report.append(f"Filled {missing_numeric_filled} missing values in numerical columns with their column median.")
        if missing_categorical_filled > 0:
            cleaning_report.append(f"Filled {missing_categorical_filled} missing values in categorical columns with 'Unknown'.")
        if missing_datetime_filled > 0:
            cleaning_report.append(f"Filled {missing_datetime_filled} missing values in date/time columns using forward/backward fill.")
        if len(date_converted_cols) > 0:
            cleaning_report.append(f"Auto-detected and converted date/time columns: {', '.join(date_converted_cols)}.")
        
        if total_missing_filled == 0 and rows_dropped == 0 and cols_dropped == 0:
            cleaning_report.append("No missing values or empty rows/columns detected. Data is pristine!")

        # ----------------- SIDEBAR CONTROLS -----------------
        st.sidebar.markdown("### ⚙️ Visualization Settings")
        
        # Categorize columns for easy selection and default choices
        all_cols = list(df.columns)
        numeric_cols = [c for c in all_cols if pd.api.types.is_numeric_dtype(df[c])]
        categorical_cols = [c for c in all_cols if not pd.api.types.is_numeric_dtype(df[c])]
        datetime_cols = [c for c in all_cols if pd.api.types.is_datetime64_any_dtype(df[c])]
        
        # Smart defaults for X and Y axes
        default_x_idx = 0
        default_y_idx = min(1, len(all_cols) - 1)
        
        # If we have datetime columns, suggest the first one as default X axis
        if len(datetime_cols) > 0:
            default_x_idx = all_cols.index(datetime_cols[0])
            # Suggest a numeric column as Y axis if available
            if len(numeric_cols) > 0:
                default_y_idx = all_cols.index(numeric_cols[0])
        elif len(categorical_cols) > 0 and len(numeric_cols) > 0:
            # Suggest first categorical as X and first numeric as Y
            default_x_idx = all_cols.index(categorical_cols[0])
            default_y_idx = all_cols.index(numeric_cols[0])

        x_axis = st.sidebar.selectbox(
            "Select X-Axis",
            options=all_cols,
            index=default_x_idx,
            help="Choose the column for the horizontal axis"
        )
        
        y_axis = st.sidebar.selectbox(
            "Select Y-Axis",
            options=all_cols,
            index=default_y_idx,
            help="Choose the column for the vertical axis"
        )
        
        # Aggregation options for categorical / bar charts
        st.sidebar.markdown("---")
        st.sidebar.markdown("### 📊 Bar Chart Options")
        
        agg_option = st.sidebar.selectbox(
            "Aggregation Mode",
            options=["None (Raw Values)", "Average (Mean)", "Sum", "Count of Records"],
            index=0,
            help="Choose how to aggregate the Y-axis data if there are duplicate X-axis categories."
        )
        
        st.sidebar.markdown("---")
        st.sidebar.markdown("### 🌿 Branding & Visuals")
        st.sidebar.info("Dashboard color scheme is set to **Forest & Mint Green** for a clean, natural, and premium finish.")

        # ----------------- MAIN METRICS BOARD -----------------
        col_m1, col_m2, col_m3, col_m4 = st.columns(4)
        
        with col_m1:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-title">Total Records</div>
                <div class="metric-value">{df.shape[0]:,}</div>
                <div class="metric-desc">Rows remaining after cleaning</div>
            </div>
            """, unsafe_allow_html=True)
            
        with col_m2:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-title">Columns</div>
                <div class="metric-value">{df.shape[1]}</div>
                <div class="metric-desc">Detected feature dimensions</div>
            </div>
            """, unsafe_allow_html=True)
            
        with col_m3:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-title">Missing Values Filled</div>
                <div class="metric-value">{total_missing_filled:,}</div>
                <div class="metric-desc">NaNs handled automatically</div>
            </div>
            """, unsafe_allow_html=True)
            
        with col_m4:
            # Memory estimate
            mem_bytes = df.memory_usage(deep=True).sum()
            if mem_bytes < 1024:
                mem_str = f"{mem_bytes} B"
            elif mem_bytes < 1024 * 1024:
                mem_str = f"{mem_bytes/1024:.1f} KB"
            else:
                mem_str = f"{mem_bytes/(1024*1024):.1f} MB"
                
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-title">RAM Footprint</div>
                <div class="metric-value">{mem_str}</div>
                <div class="metric-desc">In-memory size of data</div>
            </div>
            """, unsafe_allow_html=True)

        # ----------------- TABS SETUP -----------------
        tab_viz, tab_data, tab_stats, tab_report = st.tabs([
            "📊 Visualizations",
            "📋 Cleaned Data Viewer",
            "📈 Data Profile & Stats",
            "🧹 Cleaning Report"
        ])
        
        # 1. VISUALIZATIONS TAB
        with tab_viz:
            st.markdown("### Interactive Dashboard Charts")
            
            # Prepare plotting data
            plot_df = df.copy()
            
            # Create two columns for charts
            chart_col1, chart_col2 = st.columns(2)
            
            # --- LINE CHART (TIME SERIES OR SEQUENTIAL) ---
            with chart_col1:
                st.markdown("#### 📈 Line Chart (Sequential / Time-Series)")
                
                # Sort values by X axis if possible, to avoid crazy zig-zag lines
                sort_df = plot_df.copy()
                try:
                    sort_df = sort_df.sort_values(by=x_axis)
                except Exception:
                    pass
                
                # If Y axis is non-numeric, line chart might fail or look weird, but let plotly handle it or warn
                y_is_numeric = pd.api.types.is_numeric_dtype(sort_df[y_axis])
                
                if not y_is_numeric:
                    st.warning(f"⚠️ Y-Axis ({y_axis}) is non-numerical. Line chart may not represent trends accurately.")
                
                try:
                    fig_line = px.line(
                        sort_df,
                        x=x_axis,
                        y=y_axis,
                        color_discrete_sequence=["#2E7D32"], # Premium Forest Green
                        labels={x_axis: str(x_axis), y_axis: str(y_axis)},
                        markers=len(sort_df) < 100 # Show markers only if dataset is small
                    )
                    
                    fig_line.update_layout(
                        hovermode="x unified",
                        plot_bgcolor="#FFFFFF",
                        paper_bgcolor="#FFFFFF",
                        font_family="Outfit",
                        font_color="#1B5E20",
                        xaxis=dict(
                            showgrid=True,
                            gridcolor="#E8F5E9",
                            linecolor="#C8E6C9",
                            title=dict(font=dict(size=14, color="#1B5E20"))
                        ),
                        yaxis=dict(
                            showgrid=True,
                            gridcolor="#E8F5E9",
                            linecolor="#C8E6C9",
                            title=dict(font=dict(size=14, color="#1B5E20"))
                        ),
                        margin=dict(l=40, r=40, t=40, b=40)
                    )
                    st.plotly_chart(fig_line, use_container_width=True)
                except Exception as e:
                    st.error(f"Could not generate line chart: {e}")
            
            # --- BAR CHART (CATEGORICAL AGGREGATIONS) ---
            with chart_col2:
                st.markdown("#### 📊 Bar Chart (Categorical / Comparison)")
                
                # Determine how to plot based on Aggregation Option
                bar_plot_df = plot_df.copy()
                bar_y = y_axis
                bar_x = x_axis
                
                try:
                    if agg_option == "Average (Mean)":
                        if not pd.api.types.is_numeric_dtype(bar_plot_df[y_axis]):
                            st.warning(f"Cannot calculate Mean on non-numeric Y-Axis ({y_axis}). Plotting raw values instead.")
                        else:
                            bar_plot_df = bar_plot_df.groupby(x_axis, as_index=False)[y_axis].mean()
                            st.caption(f"ℹ️ Aggregated values: Mean of **{y_axis}** grouped by **{x_axis}**.")
                    elif agg_option == "Sum":
                        if not pd.api.types.is_numeric_dtype(bar_plot_df[y_axis]):
                            st.warning(f"Cannot calculate Sum on non-numeric Y-Axis ({y_axis}). Plotting raw values instead.")
                        else:
                            bar_plot_df = bar_plot_df.groupby(x_axis, as_index=False)[y_axis].sum()
                            st.caption(f"ℹ️ Aggregated values: Sum of **{y_axis}** grouped by **{x_axis}**.")
                    elif agg_option == "Count of Records":
                        bar_plot_df = bar_plot_df.groupby(x_axis, as_index=False).size().rename(columns={"size": "Record Count"})
                        bar_y = "Record Count"
                        st.caption(f"ℹ️ Aggregated values: Count of records grouped by **{x_axis}**.")
                    else:
                        st.caption("ℹ️ Plotting raw values without aggregation.")
                    
                    # Sort categorical bars descending if numeric Y-axis exists
                    try:
                        bar_plot_df = bar_plot_df.sort_values(by=bar_y, ascending=False).head(50)
                        if len(bar_plot_df) >= 50:
                            st.caption("⚠️ Visualizing top 50 categories for performance and clarity.")
                    except Exception:
                        pass
                        
                    fig_bar = px.bar(
                        bar_plot_df,
                        x=bar_x,
                        y=bar_y,
                        color_discrete_sequence=["#81C784"], # Premium Mint/Light Green
                        labels={bar_x: str(bar_x), bar_y: str(bar_y)}
                    )
                    
                    fig_bar.update_layout(
                        plot_bgcolor="#FFFFFF",
                        paper_bgcolor="#FFFFFF",
                        font_family="Outfit",
                        font_color="#1B5E20",
                        xaxis=dict(
                            showgrid=False,
                            linecolor="#C8E6C9",
                            title=dict(font=dict(size=14, color="#1B5E20"))
                        ),
                        yaxis=dict(
                            showgrid=True,
                            gridcolor="#E8F5E9",
                            linecolor="#C8E6C9",
                            title=dict(font=dict(size=14, color="#1B5E20"))
                        ),
                        margin=dict(l=40, r=40, t=40, b=40)
                    )
                    st.plotly_chart(fig_bar, use_container_width=True)
                except Exception as e:
                    st.error(f"Could not generate bar chart: {e}")

        # 2. CLEANED DATA VIEWER TAB
        with tab_data:
            st.markdown("### Cleaned Dataset Explorer")
            st.dataframe(df, use_container_width=True)
            
            st.markdown("### Column Data Type Map")
            # Create a table showing the data types of each column
            dtypes_df = pd.DataFrame({
                "Column Name": df.columns,
                "Detected Data Type": [str(t) for t in df.dtypes],
                "Non-Null Count": [df[c].notna().sum() for c in df.columns],
                "Null Count": [df[c].isna().sum() for c in df.columns]
            })
            st.table(dtypes_df)

        # 3. SUMMARY STATISTICS TAB
        with tab_stats:
            st.markdown("### Numerical Summary Statistics")
            if len(numeric_cols) > 0:
                st.dataframe(df[numeric_cols].describe().T, use_container_width=True)
            else:
                st.info("No numerical columns detected to compute statistics.")
                
            st.markdown("### Categorical Columns Unique Value Counts")
            char_cols = [c for c in all_cols if c not in numeric_cols]
            if len(char_cols) > 0:
                selected_char_col = st.selectbox("Select Categorical Column to analyze frequency:", char_cols)
                freq_df = df[selected_char_col].value_counts().reset_index()
                freq_df.columns = [selected_char_col, "Count"]
                freq_df["Percentage"] = (freq_df["Count"] / len(df) * 100).round(2).astype(str) + "%"
                st.dataframe(freq_df, use_container_width=True)
            else:
                st.info("No categorical columns detected to compute frequency statistics.")

        # 4. CLEANING REPORT TAB
        with tab_report:
            st.markdown("### Automatic Processing Log")
            for item in cleaning_report:
                st.markdown(f"- {item}")
                
            st.markdown("---")
            st.markdown("#### How does Verdant handle dirty data?")
            st.markdown("""
            1. **Rows & Columns Elimination**: Rows or columns where *all* elements are `NaN` or empty are automatically removed to reduce noise.
            2. **Numerical Imputation**: For any numeric column with missing values, NaNs are replaced by the **median** value of that column. Median is preferred over the mean as it is robust to outliers.
            3. **Categorical Imputation**: Any missing text, string, or object field is filled with the string **"Unknown"** to prevent database lookup/joining errors and preserve record counts.
            4. **Temporal Detection & Imputation**: The analyzer checks for date/time formats in column names and contents. Identified columns are cast to `datetime64`. Missing values in date columns are resolved using forward-fill (`ffill`) followed by backward-fill (`bfill`).
            """)
            
    except Exception as e:
        st.error(f"Error parsing CSV file: {e}")
        st.info("Please make sure the file is a valid comma-separated values (CSV) document.")
else:
    # Landing UI when no file is uploaded
    st.markdown("""
    <div style="text-align: center; padding: 3rem 1rem; background-color: #F1F8E9; border-radius: 12px; border: 1px solid #C8E6C9;">
        <h2 style="color: #1B5E20; margin-bottom: 1rem;">Welcome to Verdant CSV Analyzer!</h2>
        <p style="color: #2E7D32; font-size: 1.1rem; max-width: 600px; margin: 0 auto 2rem auto;">
            Upload your CSV file above to begin. The application will automatically inspect headers, resolve data types, impute missing values, and construct an interactive analytics dashboard.
        </p>
        <div style="font-size: 5rem; margin-bottom: 2rem;">📊</div>
    </div>
    """, unsafe_allow_html=True)
