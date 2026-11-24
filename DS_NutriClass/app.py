"""
NutriClass – Food Classification Web Application
Target   : food_name
Dataset  : synthetic_food_dataset_imbalanced
Models   : LR, DT, RF, KNN, SVM, XGBoost, GradientBoosting
"""
import os
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# ── Page config ──────────────────────────────────────────────────────────
st.set_page_config(
    page_title="NutriClass – Food Classification",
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
    background: #f1f8e9; border-radius:10px;
    padding:1rem; text-align:center;
}
.pred-card {
    background: linear-gradient(135deg,#e8f5e9,#c8e6c9);
    border-radius:12px; padding:1.5rem;
    border-left:6px solid #2e7d32;
}
</style>
""", unsafe_allow_html=True)


# ── Lazy loaders (cached) ────────────────────────────────────────────────
@st.cache_resource(show_spinner="Loading model …")
def load_classifier():
    from src.predictor import FoodClassifier
    clf = FoodClassifier()
    try:
        clf.load_model()
        return clf, None
    except Exception as e:
        return None, str(e)


@st.cache_data(show_spinner="Loading dataset …")
def load_data():
    path = 'data/raw/synthetic_food_dataset_imbalanced.csv'
    if os.path.exists(path):
        return pd.read_csv(path)
    return None


@st.cache_data(show_spinner=False)
def load_model_comparison():
    path = 'models/model_comparison.csv'
    if os.path.exists(path):
        return pd.read_csv(path)
    return None


# ── Sidebar navigation ───────────────────────────────────────────────────
st.sidebar.image("https://img.icons8.com/color/96/salad.png", width=80)
st.sidebar.title("NutriClass")
st.sidebar.caption("Food Classification · Nutritional Data")

page = st.sidebar.radio(
    "Navigate",
    ["🏠 Home", "🔮 Predict Food", "📊 Batch Prediction", "📈 Data Insights", "🤖 Model Results"],
)

clf, clf_err = load_classifier()
df           = load_data()
df_models    = load_model_comparison()

# ══════════════════════════════════════════════════════════════════════════
# HOME
# ══════════════════════════════════════════════════════════════════════════
if page == "🏠 Home":
    st.title("🥗 NutriClass: Food Classification Using Nutritional Data")
    st.markdown("**Classify food by its exact name using 8 nutritional features and 7 ML models.**")
    st.markdown("---")

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.markdown('<div class="metric-box"><h2>31</h2><p>Food Items</p></div>',
                    unsafe_allow_html=True)
    with c2:
        st.markdown('<div class="metric-box"><h2>8</h2><p>Nutritional Features</p></div>',
                    unsafe_allow_html=True)
    with c3:
        st.markdown('<div class="metric-box"><h2>7</h2><p>ML Models</p></div>',
                    unsafe_allow_html=True)
    with c4:
        n = len(df) if df is not None else "–"
        st.markdown(f'<div class="metric-box"><h2>{n}</h2><p>Total Samples</p></div>',
                    unsafe_allow_html=True)

    st.markdown("---")
    c1, c2 = st.columns(2)
    with c1:
        st.subheader("Project Overview")
        st.markdown("""
**Problem:** Classify food items by name from their nutritional profile.

**Target variable:** `food_name` – the exact food (e.g. *Chicken Breast*, *Apple*).

**Features used:**
| Feature | Unit |
|---------|------|
| Calories | kcal |
| Protein | g |
| Carbohydrates | g |
| Fat | g |
| Fiber | g |
| Sugar | g |
| Sodium | mg |
| Vitamin C | mg |

**Business value:** Powers real-time diet planning apps where a user enters nutritional targets
and the system predicts the exact allowed food.
        """)

    with c2:
        st.subheader("Models Trained")
        for m in ["Logistic Regression", "Decision Tree", "Random Forest",
                  "K-Nearest Neighbors", "SVM", "XGBoost", "Gradient Boosting"]:
            st.markdown(f"✅ {m}")

        st.markdown("---")
        st.subheader("Approach")
        steps = ["Data Generation (imbalanced)", "EDA & Visualisation",
                 "Preprocessing (impute, deduplicate, cap outliers)",
                 "Feature Engineering (scaling, PCA option)",
                 "Model Training with Cross-Validation",
                 "Evaluation (Accuracy, Precision, Recall, F1, CM)",
                 "Streamlit Web Application"]
        for i, s in enumerate(steps, 1):
            st.markdown(f"{i}. {s}")

    # Feature importance (from RF if available)
    if clf:
        fi = clf.get_feature_importance()
        if fi is not None:
            st.markdown("---")
            st.subheader("Feature Importance (Best Model)")
            fig = px.bar(fi, x='importance', y='feature', orientation='h',
                         color='importance', color_continuous_scale='Greens',
                         title='Nutritional Feature Importance')
            fig.update_layout(height=350, yaxis=dict(autorange='reversed'))
            st.plotly_chart(fig, use_container_width=True)

    # Model comparison bar if CSV exists
    if df_models is not None:
        st.markdown("---")
        st.subheader("Model Accuracy Overview")
        fig = px.bar(df_models, x='Model', y='Test_Accuracy',
                     color='Test_Accuracy', color_continuous_scale='Greens',
                     text=df_models['Test_Accuracy'].map(lambda v: f"{v:.3f}"),
                     title='Test Accuracy of All 7 Models')
        fig.update_traces(textposition='outside')
        fig.update_layout(yaxis_range=[0, 1.05])
        st.plotly_chart(fig, use_container_width=True)

    if clf_err:
        st.error(f"⚠️ Model not loaded: {clf_err}")
        st.info("Run  `python src/train_model.py`  to train the models first.")


# ══════════════════════════════════════════════════════════════════════════
# PREDICT FOOD
# ══════════════════════════════════════════════════════════════════════════
elif page == "🔮 Predict Food":
    st.title("🔮 Predict Food Name")
    st.markdown("Enter the nutritional values to get the exact predicted food name.")

    if clf_err:
        st.error(f"Model not available: {clf_err}")
        st.info("Run  `python src/train_model.py`  to train the models first.")
    else:
        c1, c2 = st.columns(2)
        with c1:
            st.subheader("Macronutrients")
            calories  = st.number_input("Calories (kcal)", 0.0, 900.0, 100.0, 1.0)
            protein_g = st.number_input("Protein (g)",     0.0, 100.0, 5.0,  0.1)
            carbs_g   = st.number_input("Carbohydrates (g)", 0.0, 100.0, 20.0, 0.1)
            fat_g     = st.number_input("Fat (g)",          0.0, 100.0, 2.0,  0.1)

        with c2:
            st.subheader("Micronutrients")
            fiber_g     = st.number_input("Fiber (g)",       0.0, 50.0,   3.0,  0.1)
            sugar_g     = st.number_input("Sugar (g)",       0.0, 100.0, 10.0,  0.1)
            sodium_mg   = st.number_input("Sodium (mg)",     0.0, 1000.0, 50.0, 1.0)
            vitamin_c_mg= st.number_input("Vitamin C (mg)",  0.0, 200.0, 10.0,  0.1)

        # Quick-fill buttons
        st.markdown("**Quick fill examples:**")
        qc1, qc2, qc3, qc4 = st.columns(4)
        examples = {
            "🍎 Apple":          (52, 0.3, 14, 0.2, 2.4, 10,  1,  5),
            "🍗 Chicken Breast": (165, 31, 0.5, 3.6, 0,  0,  74,  0),
            "🥦 Broccoli":       (34, 2.8, 7,  0.4, 2.6, 1.7, 33, 89),
            "🍚 Rice":           (130, 3,  28, 0.3, 0.5, 0.2,  2,  0),
        }
        # (examples are shown as reference only – user adjusts inputs above)
        with qc1:
            st.caption("🍎 Apple: 52 cal, 0.3g prot, 14g carb, 0.2g fat, 2.4g fib, 10g sug, 1mg sod, 5mg vitC")
        with qc2:
            st.caption("🍗 Chicken: 165 cal, 31g prot, 0.5g carb, 3.6g fat, 0g fib, 0g sug, 74mg sod, 0mg vitC")
        with qc3:
            st.caption("🥦 Broccoli: 34 cal, 2.8g prot, 7g carb, 0.4g fat, 2.6g fib, 1.7g sug, 33mg sod, 89mg vitC")
        with qc4:
            st.caption("🍚 Rice: 130 cal, 3g prot, 28g carb, 0.3g fat, 0.5g fib, 0.2g sug, 2mg sod, 0mg vitC")

        if st.button("🔍 Predict Food Name", use_container_width=True):
            with st.spinner("Classifying …"):
                food, conf, proba = clf.predict(
                    calories, protein_g, carbs_g, fat_g,
                    fiber_g, sugar_g, sodium_mg, vitamin_c_mg)

            st.markdown("---")
            c1, c2 = st.columns([2, 1])
            with c1:
                st.markdown(f"""
<div class="pred-card">
  <h2>🍽️ Predicted Food: <strong>{food}</strong></h2>
  <h4>Confidence: {conf:.1%}</h4>
</div>
""", unsafe_allow_html=True)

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

            st.markdown("#### Probability Distribution (all food classes)")
            prob_df = pd.DataFrame({
                'Food': clf.label_encoder.classes_,
                'Probability': proba
            }).sort_values('Probability', ascending=False).head(15)

            fig = px.bar(prob_df, x='Food', y='Probability',
                         color='Probability', color_continuous_scale='Greens',
                         title='Top 15 Predicted Probabilities')
            fig.update_layout(xaxis_tickangle=-40)
            st.plotly_chart(fig, use_container_width=True)

            st.markdown("#### All Probabilities")
            full_df = pd.DataFrame({
                'Food': clf.label_encoder.classes_,
                'Probability': proba
            }).sort_values('Probability', ascending=False)
            for _, row in full_df.iterrows():
                st.progress(float(row['Probability']),
                            text=f"{row['Food']}: {row['Probability']:.2%}")


# ══════════════════════════════════════════════════════════════════════════
# BATCH PREDICTION
# ══════════════════════════════════════════════════════════════════════════
elif page == "📊 Batch Prediction":
    st.title("📊 Batch Prediction")
    st.markdown("Upload a CSV with nutritional columns to predict food names for multiple rows.")

    if clf_err:
        st.error(f"Model not available: {clf_err}")
        st.info("Run  `python src/train_model.py`  to train the models first.")
    else:
        REQUIRED = ['calories', 'protein_g', 'carbs_g', 'fat_g',
                    'fiber_g', 'sugar_g', 'sodium_mg', 'vitamin_c_mg']

        up = st.file_uploader("Upload CSV", type=['csv'])

        # Always show template
        with st.expander("📋 CSV Template (copy & save as .csv)"):
            tpl = pd.DataFrame({
                'calories':     [52,  165, 34, 130],
                'protein_g':    [0.3,  31, 2.8, 3],
                'carbs_g':      [14,  0.5,  7, 28],
                'fat_g':        [0.2, 3.6, 0.4, 0.3],
                'fiber_g':      [2.4,   0, 2.6, 0.5],
                'sugar_g':      [10,    0, 1.7, 0.2],
                'sodium_mg':    [1,    74,  33,   2],
                'vitamin_c_mg': [5,     0,  89,   0],
            })
            st.dataframe(tpl)
            st.download_button("⬇ Download template", tpl.to_csv(index=False),
                               "template.csv", "text/csv")

        if up:
            udf = pd.read_csv(up)
            st.subheader("Uploaded Data")
            st.dataframe(udf.head(10))

            missing_cols = [c for c in REQUIRED if c not in udf.columns]
            if missing_cols:
                st.error(f"Missing columns: {missing_cols}")
            else:
                if st.button("🚀 Run Batch Prediction", use_container_width=True):
                    with st.spinner("Predicting …"):
                        result = clf.predict_batch(udf)

                    st.success(f"✅ Done – {len(result)} rows predicted.")
                    st.dataframe(result)

                    csv_out = result.to_csv(index=False)
                    st.download_button("⬇ Download results", csv_out,
                                       "predictions.csv", "text/csv")

                    fig = px.pie(result, names='predicted_food',
                                 title='Distribution of Predicted Foods')
                    st.plotly_chart(fig, use_container_width=True)


# ══════════════════════════════════════════════════════════════════════════
# DATA INSIGHTS
# ══════════════════════════════════════════════════════════════════════════
elif page == "📈 Data Insights":
    st.title("📈 Data Insights & EDA")

    if df is None:
        st.warning("Dataset not found. Run `python generate_data.py` first.")
    else:
        # Overview
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Rows",       len(df))
        c2.metric("Food types", df['food_name'].nunique())
        c3.metric("Categories", df['category'].nunique())
        c4.metric("Missing",    int(df.isnull().sum().sum()))

        st.markdown("---")

        # 1. Class distribution (imbalanced)
        st.subheader("1 · Class Distribution (food_name) — Imbalanced Dataset")
        cnt = df['food_name'].value_counts().reset_index()
        cnt.columns = ['Food', 'Count']
        fig = px.bar(cnt, x='Food', y='Count', color='Count',
                     color_continuous_scale='Greens',
                     title='Sample count per food (imbalanced)')
        fig.update_layout(xaxis_tickangle=-45)
        st.plotly_chart(fig, use_container_width=True)

        # 2. Category distribution
        st.subheader("2 · Category Distribution")
        cat_cnt = df['category'].value_counts().reset_index()
        cat_cnt.columns = ['Category', 'Count']
        fig = px.pie(cat_cnt, names='Category', values='Count',
                     title='Samples per food category',
                     color_discrete_sequence=px.colors.sequential.Greens[::-1])
        st.plotly_chart(fig, use_container_width=True)

        # 3. Missing values
        st.subheader("3 · Missing Values")
        miss = df.isnull().sum().reset_index()
        miss.columns = ['Column', 'Missing']
        miss = miss[miss['Missing'] > 0]
        if len(miss):
            fig = px.bar(miss, x='Column', y='Missing', color='Missing',
                         title='Missing value count per column',
                         color_continuous_scale='Reds')
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No missing values in the dataset.")

        # 4. Nutritional distributions
        st.subheader("4 · Nutritional Feature Distributions")
        num_cols = ['calories', 'protein_g', 'carbs_g', 'fat_g',
                    'fiber_g', 'sugar_g', 'sodium_mg', 'vitamin_c_mg']
        feat = st.selectbox("Select feature", num_cols)
        fig = px.box(df, x='category', y=feat, color='category',
                     title=f'{feat} by food category',
                     color_discrete_sequence=px.colors.qualitative.Set2)
        st.plotly_chart(fig, use_container_width=True)

        # 5. Scatter
        st.subheader("5 · Feature Scatter")
        cx, cy = st.columns(2)
        with cx:
            fx = st.selectbox("X-axis", num_cols, index=0)
        with cy:
            fy = st.selectbox("Y-axis", num_cols, index=1)
        fig = px.scatter(df, x=fx, y=fy, color='category',
                         hover_data=['food_name'],
                         title=f'{fx} vs {fy}',
                         color_discrete_sequence=px.colors.qualitative.Set2)
        st.plotly_chart(fig, use_container_width=True)

        # 6. Correlation heatmap
        st.subheader("6 · Correlation Heatmap")
        corr = df[num_cols].corr()
        fig = px.imshow(corr, text_auto='.2f',
                        color_continuous_scale='RdBu',
                        title='Feature Correlation Matrix')
        st.plotly_chart(fig, use_container_width=True)

        # 7. Stats table
        st.subheader("7 · Descriptive Statistics")
        st.dataframe(df[num_cols].describe().T.style.background_gradient(cmap='Greens'))


# ══════════════════════════════════════════════════════════════════════════
# MODEL RESULTS
# ══════════════════════════════════════════════════════════════════════════
elif page == "🤖 Model Results":
    st.title("🤖 Model Comparison & Evaluation")

    if df_models is None:
        st.warning("No model results found. Run `python src/train_model.py` first.")
    else:
        st.subheader("All 7 Models — Performance Summary")
        styled = df_models.style.background_gradient(subset=['Test_Accuracy', 'F1'],
                                                       cmap='Greens')
        st.dataframe(styled, use_container_width=True)

        st.markdown("---")

        # Accuracy bar
        fig = px.bar(df_models, x='Model', y='Test_Accuracy',
                     color='Test_Accuracy', color_continuous_scale='Greens',
                     text=df_models['Test_Accuracy'].map(lambda v: f"{v:.3f}"),
                     title='Test Accuracy – All Models')
        fig.update_traces(textposition='outside')
        fig.update_layout(yaxis_range=[0, 1.1])
        st.plotly_chart(fig, use_container_width=True)

        # Grouped metrics
        melt = df_models.melt(id_vars='Model',
                               value_vars=['Test_Accuracy', 'Precision', 'Recall', 'F1'],
                               var_name='Metric', value_name='Score')
        fig = px.bar(melt, x='Model', y='Score', color='Metric', barmode='group',
                     title='Accuracy / Precision / Recall / F1 — Side-by-Side',
                     color_discrete_sequence=px.colors.qualitative.Set2)
        fig.update_layout(xaxis_tickangle=-30, yaxis_range=[0, 1.1])
        st.plotly_chart(fig, use_container_width=True)

        # CV accuracy
        if 'CV_Accuracy' in df_models.columns:
            fig = px.scatter(df_models, x='Model', y='CV_Accuracy',
                             error_y='CV_Std',
                             title='5-Fold Cross-Validation Accuracy ± Std',
                             color='CV_Accuracy', color_continuous_scale='Blues',
                             size=[10]*len(df_models))
            fig.update_layout(xaxis_tickangle=-30, yaxis_range=[0, 1.1])
            st.plotly_chart(fig, use_container_width=True)

        # Best model highlight
        best = df_models.iloc[0]
        st.markdown(f"""
---
### 🏆 Best Model: **{best['Model']}**
| Metric | Score |
|--------|-------|
| Test Accuracy  | {best['Test_Accuracy']:.4f} |
| Precision      | {best['Precision']:.4f} |
| Recall         | {best['Recall']:.4f} |
| F1-Score       | {best['F1']:.4f} |
| CV Accuracy    | {best.get('CV_Accuracy', 'N/A')} ± {best.get('CV_Std', '')} |
""")
