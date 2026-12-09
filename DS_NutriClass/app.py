# -*- coding: utf-8 -*-
"""
NutriClass - Food Classification Web Application
Target   : Food_Name  (10 food classes)
Dataset  : food_nutrition_100x_live (75,000 rows)
Features : 11 nutritional attributes
Models   : LR, DT, RF, KNN, SVM, XGBoost, Gradient Boosting
"""
import os, sys
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

# Fix working directory to script location
ROOT = os.path.dirname(os.path.abspath(__file__))
os.chdir(ROOT)
sys.path.insert(0, ROOT)

REAL_DATA = r'd:\Raghul guvi\All_guvi_proejct\NutriClass-Food-Classification-Using-Nutritional-Data\data\raw\food_nutrition_100x_live (1).csv'

FEAT = ['Calories', 'Protein', 'Fat', 'Carbs', 'Sugar',
        'Fiber', 'Sodium', 'Cholesterol', 'Glycemic_Index',
        'Water_Content', 'Serving_Size']

FEAT_UNITS = {
    'Calories': 'kcal', 'Protein': 'g', 'Fat': 'g', 'Carbs': 'g',
    'Sugar': 'g', 'Fiber': 'g', 'Sodium': 'mg', 'Cholesterol': 'mg',
    'Glycemic_Index': '', 'Water_Content': '%', 'Serving_Size': 'g'
}

FEAT_DEFAULTS = {
    'Calories': 100.0, 'Protein': 5.0, 'Fat': 2.0, 'Carbs': 20.0,
    'Sugar': 5.0, 'Fiber': 2.0, 'Sodium': 50.0, 'Cholesterol': 10.0,
    'Glycemic_Index': 50.0, 'Water_Content': 70.0, 'Serving_Size': 100.0
}

FEAT_RANGES = {
    'Calories': (0.0, 900.0), 'Protein': (0.0, 100.0), 'Fat': (0.0, 100.0),
    'Carbs': (0.0, 100.0), 'Sugar': (0.0, 100.0), 'Fiber': (0.0, 50.0),
    'Sodium': (0.0, 2000.0), 'Cholesterol': (0.0, 500.0),
    'Glycemic_Index': (0.0, 100.0), 'Water_Content': (0.0, 100.0),
    'Serving_Size': (0.0, 500.0)
}

# ── Page config ──────────────────────────────────────────────────────────
st.set_page_config(
    page_title="NutriClass - Food Classification",
    page_icon="🥗",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
h1  { color: #2e7d32; }
h2  { color: #388e3c; }
h3  { color: #43a047; }
.metric-box {
    background:#f1f8e9; border-radius:10px;
    padding:1rem; text-align:center;
}
.pred-card {
    background: linear-gradient(135deg,#e8f5e9,#c8e6c9);
    border-radius:12px; padding:1.5rem;
    border-left:6px solid #2e7d32;
}
</style>
""", unsafe_allow_html=True)


# ── Cached loaders ───────────────────────────────────────────────────────
@st.cache_resource(show_spinner="Loading model...")
def load_classifier():
    from src.predictor import FoodClassifier
    clf = FoodClassifier()
    try:
        clf.load_model()
        return clf, None
    except Exception as e:
        return None, str(e)


@st.cache_data(show_spinner="Loading dataset...")
def load_data():
    if os.path.exists(REAL_DATA):
        df = pd.read_csv(REAL_DATA)
        return df
    return None


@st.cache_data
def load_model_comparison():
    path = os.path.join(ROOT, 'models', 'model_comparison.csv')
    if os.path.exists(path):
        return pd.read_csv(path)
    return None


# ── Sidebar ──────────────────────────────────────────────────────────────
st.sidebar.image("https://img.icons8.com/color/96/salad.png", width=80)
st.sidebar.title("NutriClass")
st.sidebar.caption("Food Classification | Nutritional Data")
page = st.sidebar.radio("Navigate", [
    "Home",
    "Predict Food",
    "Batch Prediction",
    "EDA Dashboard",
    "Model Results"
])

clf, clf_err = load_classifier()
df           = load_data()
df_models    = load_model_comparison()

# ══════════════════════════════════════════════════════════════════════════
# HOME
# ══════════════════════════════════════════════════════════════════════════
if page == "Home":
    st.title("NutriClass: Food Classification Using Nutritional Data")
    st.markdown("**Classify food by its exact name using 11 nutritional features and 7 ML models.**")
    st.markdown("---")

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.markdown('<div class="metric-box"><h2>10</h2><p>Food Classes</p></div>', unsafe_allow_html=True)
    with c2:
        st.markdown('<div class="metric-box"><h2>11</h2><p>Nutritional Features</p></div>', unsafe_allow_html=True)
    with c3:
        st.markdown('<div class="metric-box"><h2>7</h2><p>ML Models</p></div>', unsafe_allow_html=True)
    with c4:
        n = f"{len(df):,}" if df is not None else "75,000"
        st.markdown(f'<div class="metric-box"><h2>{n}</h2><p>Total Samples</p></div>', unsafe_allow_html=True)

    st.markdown("---")
    c1, c2 = st.columns(2)
    with c1:
        st.subheader("Project Overview")
        st.markdown("""
**Problem:** Classify food items by exact name from their nutritional profile.

**Target variable:** `Food_Name` - exact food (e.g. *Chicken*, *Apple*, *Milk*)

**Features (11 nutritional attributes):**
| Feature | Unit |
|---------|------|
| Calories | kcal |
| Protein | g |
| Fat | g |
| Carbohydrates | g |
| Sugar | g |
| Fiber | g |
| Sodium | mg |
| Cholesterol | mg |
| Glycemic Index | - |
| Water Content | % |
| Serving Size | g |

**Dataset:** 75,000 rows, 10 food classes
        """)

    with c2:
        st.subheader("7 Models Trained")
        models_acc = {
            "Random Forest":       "98.65%",
            "XGBoost":             "98.08%",
            "Gradient Boosting":   "96.92%",
            "SVM":                 "93.65%",
            "Decision Tree":       "93.08%",
            "KNN":                 "92.69%",
            "Logistic Regression": "92.12%",
        }
        for m, a in models_acc.items():
            st.markdown(f"{'🏆' if '98.65' in a else '✅'} **{m}** - {a}")

    if df_models is not None:
        st.markdown("---")
        st.subheader("Model Accuracy Comparison")
        fig = px.bar(df_models, x='Model', y='Test_Accuracy',
                     color='Test_Accuracy', color_continuous_scale='Greens',
                     text=df_models['Test_Accuracy'].map(lambda v: f"{v:.2%}"),
                     title='Test Accuracy - All 7 Models')
        fig.update_traces(textposition='outside')
        fig.update_layout(yaxis_range=[0, 1.1], yaxis_tickformat='%')
        st.plotly_chart(fig, use_container_width=True)

    if clf and not clf_err:
        fi = clf.get_feature_importance()
        if fi is not None:
            st.markdown("---")
            st.subheader("Feature Importance (Best Model - Random Forest)")
            fig = px.bar(fi, x='importance', y='feature', orientation='h',
                         color='importance', color_continuous_scale='Greens',
                         title='Nutritional Feature Importance')
            fig.update_layout(height=400, yaxis=dict(autorange='reversed'))
            st.plotly_chart(fig, use_container_width=True)

    if clf_err:
        st.error(f"Model not loaded: {clf_err}")

# ══════════════════════════════════════════════════════════════════════════
# PREDICT FOOD
# ══════════════════════════════════════════════════════════════════════════
elif page == "Predict Food":
    st.title("Predict Food Name")
    st.markdown("Enter nutritional values to predict the exact food name.")

    if clf_err:
        st.error(f"Model not available: {clf_err}")
    else:
        c1, c2 = st.columns(2)
        inputs = {}

        with c1:
            st.subheader("Macronutrients")
            for feat in ['Calories', 'Protein', 'Fat', 'Carbs', 'Sugar', 'Fiber']:
                mn, mx = FEAT_RANGES[feat]
                inputs[feat] = st.number_input(
                    f"{feat} ({FEAT_UNITS[feat]})", mn, mx,
                    FEAT_DEFAULTS[feat], 0.1)

        with c2:
            st.subheader("Micronutrients & Other")
            for feat in ['Sodium', 'Cholesterol', 'Glycemic_Index', 'Water_Content', 'Serving_Size']:
                mn, mx = FEAT_RANGES[feat]
                inputs[feat] = st.number_input(
                    f"{feat} ({FEAT_UNITS[feat]})", mn, mx,
                    FEAT_DEFAULTS[feat], 0.1)

        st.markdown("---")
        st.markdown("**Quick fill examples:**")
        q1, q2, q3, q4 = st.columns(4)
        q1.caption("Apple: 52 cal, 0.3g prot, 0.2g fat, 14g carb, 10g sug, 2.4g fib, 1mg sod, 0mg chol, GI:36, 86% water, 100g")
        q2.caption("Chicken: 165 cal, 31g prot, 3.6g fat, 0g carb, 0g sug, 0g fib, 74mg sod, 85mg chol, GI:0, 65% water, 100g")
        q3.caption("Milk: 61 cal, 3.2g prot, 3.3g fat, 4.8g carb, 5g sug, 0g fib, 44mg sod, 10mg chol, GI:40, 88% water, 240g")
        q4.caption("Rice: 130 cal, 2.7g prot, 0.3g fat, 28g carb, 0g sug, 0.4g fib, 1mg sod, 0mg chol, GI:72, 68% water, 158g")

        if st.button("Predict Food Name", use_container_width=True, type="primary"):
            with st.spinner("Classifying..."):
                raw = np.array([[inputs[f] for f in FEAT]])
                food, conf, proba = clf.predict_raw(raw)

            st.markdown("---")
            c1, c2 = st.columns([2, 1])
            with c1:
                st.markdown(f"""
<div class="pred-card">
  <h2>Predicted Food: <strong>{food}</strong></h2>
  <h4>Confidence: {conf:.1%}</h4>
</div>""", unsafe_allow_html=True)
            with c2:
                fig = go.Figure(go.Indicator(
                    mode="gauge+number",
                    value=conf * 100,
                    number={'suffix': '%'},
                    title={'text': "Confidence"},
                    gauge={'axis': {'range': [0, 100]},
                           'bar': {'color': '#2e7d32'},
                           'steps': [{'range': [0, 50], 'color': '#ffcdd2'},
                                     {'range': [50, 75], 'color': '#fff9c4'},
                                     {'range': [75, 100], 'color': '#c8e6c9'}]}
                ))
                fig.update_layout(height=240, margin=dict(t=40, b=0))
                st.plotly_chart(fig, use_container_width=True)

            st.markdown("#### Probability for all food classes")
            prob_df = pd.DataFrame({
                'Food': clf.label_encoder.classes_,
                'Probability': proba
            }).sort_values('Probability', ascending=False)

            fig = px.bar(prob_df, x='Food', y='Probability',
                         color='Probability', color_continuous_scale='Greens',
                         title='Prediction Probabilities per Food Class')
            fig.update_layout(xaxis_tickangle=-40, yaxis_tickformat='%')
            st.plotly_chart(fig, use_container_width=True)


# ══════════════════════════════════════════════════════════════════════════
# BATCH PREDICTION
# ══════════════════════════════════════════════════════════════════════════
elif page == "Batch Prediction":
    st.title("Batch Prediction")
    st.markdown("Upload a CSV with nutritional columns to classify multiple food items at once.")

    if clf_err:
        st.error(f"Model not available: {clf_err}")
    else:
        with st.expander("Required CSV columns"):
            st.write(FEAT)
            tpl = pd.DataFrame({f: [FEAT_DEFAULTS[f]] for f in FEAT})
            st.dataframe(tpl)
            st.download_button("Download template CSV", tpl.to_csv(index=False),
                               "template.csv", "text/csv")

        up = st.file_uploader("Upload CSV", type=['csv'])
        if up:
            udf = pd.read_csv(up)
            st.dataframe(udf.head(10))
            missing = [c for c in FEAT if c not in udf.columns]
            if missing:
                st.error(f"Missing columns: {missing}")
            else:
                if st.button("Run Batch Prediction", use_container_width=True, type="primary"):
                    with st.spinner("Predicting..."):
                        result = clf.predict_batch(udf)
                    st.success(f"Done - {len(result)} rows predicted.")
                    st.dataframe(result)
                    st.download_button("Download results", result.to_csv(index=False),
                                       "predictions.csv", "text/csv")
                    fig = px.pie(result, names='predicted_food',
                                 title='Distribution of Predicted Foods')
                    st.plotly_chart(fig, use_container_width=True)


# ══════════════════════════════════════════════════════════════════════════
# EDA DASHBOARD
# ══════════════════════════════════════════════════════════════════════════
elif page == "EDA Dashboard":
    st.title("EDA Dashboard - Exploratory Data Analysis")

    if df is None:
        st.error("Dataset not found.")
    else:
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Total Rows",    f"{len(df):,}")
        c2.metric("Food Classes",  df['Food_Name'].nunique())
        c3.metric("Features",      len(FEAT))
        c4.metric("Missing Values", int(df.isnull().sum().sum()))

        st.markdown("---")

        # 1. Class distribution
        st.subheader("1. Class Distribution (Food_Name) - Imbalanced Dataset")
        cnt = df['Food_Name'].value_counts().reset_index()
        cnt.columns = ['Food', 'Count']
        fig = px.bar(cnt, x='Food', y='Count', color='Count',
                     color_continuous_scale='Greens',
                     title='Sample count per food class')
        fig.update_layout(xaxis_tickangle=-30)
        st.plotly_chart(fig, use_container_width=True)

        # 2. Pie chart
        st.subheader("2. Food Class Proportion")
        fig = px.pie(cnt, names='Food', values='Count',
                     title='Proportion of each food class',
                     color_discrete_sequence=px.colors.sequential.Greens[::-1])
        st.plotly_chart(fig, use_container_width=True)

        # 3. Missing values
        st.subheader("3. Missing Values Check")
        miss = df.isnull().sum().reset_index()
        miss.columns = ['Column', 'Missing']
        miss = miss[miss['Missing'] > 0]
        if len(miss):
            fig = px.bar(miss, x='Column', y='Missing', color='Missing',
                         title='Missing values per column', color_continuous_scale='Reds')
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.success("No missing values in the dataset!")

        # 4. Feature distributions
        st.subheader("4. Nutritional Feature Distributions")
        feat_sel = st.selectbox("Select feature", FEAT)
        fig = px.box(df, x='Food_Name', y=feat_sel, color='Food_Name',
                     title=f'{feat_sel} distribution by food class')
        fig.update_layout(xaxis_tickangle=-30, showlegend=False)
        st.plotly_chart(fig, use_container_width=True)

        # 5. Histogram
        fig = px.histogram(df, x=feat_sel, color='Food_Name', barmode='overlay',
                           title=f'{feat_sel} histogram by food class', opacity=0.6)
        st.plotly_chart(fig, use_container_width=True)

        # 6. Scatter
        st.subheader("5. Feature Scatter Plot")
        cx, cy = st.columns(2)
        fx = cx.selectbox("X-axis", FEAT, index=0)
        fy = cy.selectbox("Y-axis", FEAT, index=1)
        fig = px.scatter(df.sample(min(5000, len(df))), x=fx, y=fy,
                         color='Food_Name', hover_data=['Food_Name'],
                         title=f'{fx} vs {fy} (sample of 5000)')
        st.plotly_chart(fig, use_container_width=True)

        # 7. Correlation heatmap
        st.subheader("6. Correlation Heatmap")
        corr = df[FEAT].corr()
        fig = px.imshow(corr, text_auto='.2f', color_continuous_scale='RdBu',
                        title='Feature Correlation Matrix')
        st.plotly_chart(fig, use_container_width=True)

        # 8. Descriptive stats
        st.subheader("7. Descriptive Statistics")
        st.dataframe(df[FEAT].describe().T.style.background_gradient(cmap='Greens'),
                     use_container_width=True)

        # 9. Outlier detection
        st.subheader("8. Outlier Detection (IQR)")
        outlier_counts = {}
        for col in FEAT:
            Q1, Q3 = df[col].quantile(0.25), df[col].quantile(0.75)
            IQR = Q3 - Q1
            outliers = ((df[col] < Q1 - 1.5*IQR) | (df[col] > Q3 + 1.5*IQR)).sum()
            outlier_counts[col] = outliers
        out_df = pd.DataFrame(list(outlier_counts.items()), columns=['Feature', 'Outlier Count'])
        fig = px.bar(out_df, x='Feature', y='Outlier Count',
                     color='Outlier Count', color_continuous_scale='Oranges',
                     title='Outlier count per feature (IQR method)')
        st.plotly_chart(fig, use_container_width=True)


# ══════════════════════════════════════════════════════════════════════════
# MODEL RESULTS
# ══════════════════════════════════════════════════════════════════════════
elif page == "Model Results":
    st.title("Model Comparison & Evaluation")

    if df_models is None:
        st.warning("No model results found.")
    else:
        st.subheader("All 7 Models - Performance Summary")
        st.dataframe(
            df_models.style.background_gradient(subset=['Test_Accuracy', 'F1'], cmap='Greens'),
            use_container_width=True
        )

        st.markdown("---")
        # Accuracy bar
        fig = px.bar(df_models, x='Model', y='Test_Accuracy',
                     color='Test_Accuracy', color_continuous_scale='Greens',
                     text=df_models['Test_Accuracy'].map(lambda v: f"{v:.2%}"),
                     title='Test Accuracy - All 7 Models')
        fig.update_traces(textposition='outside')
        fig.update_layout(yaxis_range=[0, 1.1], yaxis_tickformat='%')
        st.plotly_chart(fig, use_container_width=True)

        # Grouped metrics
        melt = df_models.melt(
            id_vars='Model',
            value_vars=['Test_Accuracy', 'Precision', 'Recall', 'F1'],
            var_name='Metric', value_name='Score')
        fig = px.bar(melt, x='Model', y='Score', color='Metric', barmode='group',
                     title='Accuracy / Precision / Recall / F1 - All Models',
                     color_discrete_sequence=px.colors.qualitative.Set2)
        fig.update_layout(xaxis_tickangle=-30, yaxis_range=[0, 1.1], yaxis_tickformat='%')
        st.plotly_chart(fig, use_container_width=True)

        # CV accuracy
        if 'CV_Accuracy' in df_models.columns:
            fig = px.scatter(df_models, x='Model', y='CV_Accuracy',
                             error_y='CV_Std',
                             title='5-Fold Cross-Validation Accuracy +/- Std',
                             color='CV_Accuracy', color_continuous_scale='Blues',
                             size=[10]*len(df_models))
            fig.update_layout(xaxis_tickangle=-30, yaxis_range=[0, 1.1], yaxis_tickformat='%')
            st.plotly_chart(fig, use_container_width=True)

        # Best model highlight
        best = df_models.iloc[0]
        st.markdown(f"""
---
### Best Model: **{best['Model']}**
| Metric | Score |
|--------|-------|
| Test Accuracy | {best['Test_Accuracy']:.4f} ({best['Test_Accuracy']:.2%}) |
| Precision     | {best['Precision']:.4f} |
| Recall        | {best['Recall']:.4f} |
| F1-Score      | {best['F1']:.4f} |
| CV Accuracy   | {best.get('CV_Accuracy', 'N/A')} +/- {best.get('CV_Std', '')} |

**Dataset:** 75,000 rows | **Classes:** 10 food types | **Features:** 11 nutritional attributes
""")
