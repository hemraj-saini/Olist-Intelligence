import streamlit as st
import pandas as pd
import time
import plotly.express as px
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

SRC_PATH = BASE_DIR / "Fright_Cost_prediction" / "src"

if str(SRC_PATH) not in sys.path:
    sys.path.insert(0, str(SRC_PATH))   # append ki jagah insert

from predict import FreightPredictor

# ------------------------------
# Apply Existing Project Pipeline
# ------------------------------

predictor = FreightPredictor()
# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Freight Cost Prediction",
    page_icon="🚚",
    layout="wide"
)

# =====================================================
# CUSTOM CSS
# =====================================================

st.markdown("""
<style>

/* ---------------- Hide Streamlit ---------------- */

#MainMenu,
footer,
header{
    visibility:hidden;
}

/* ---------------- Main Background ---------------- */

.stApp{
    background-color:#111827;
}

/* ---------------- Main Container ---------------- */

.block-container{

    padding-top:2rem;
    padding-bottom:2rem;
    padding-left:3rem;
    padding-right:3rem;

}

/* ---------------- Buttons ---------------- */

.stButton>button{

    width:100%;
    height:55px;

    border:none;
    border-radius:12px;

    background:#2563EB;
    color:white;

    font-size:18px;
    font-weight:600;

    transition:0.3s;

}

.stButton>button:hover{

    background:#1D4ED8;
    transform:translateY(-2px);

}

/* ---------------- Metric Cards ---------------- */

div[data-testid="metric-container"]{

    background:#1F2937;
    border:1px solid #374151;

    border-radius:14px;

    padding:20px;

    box-shadow:0 8px 20px rgba(0,0,0,.25);

}

/* ---------------- DataFrame ---------------- */

[data-testid="stDataFrame"]{

    border-radius:12px;

}

/* ---------------- Inputs ---------------- */

.stTextInput input,
.stNumberInput input{

    background-color:#1F2937 !important;

    color:white !important;

    border:1px solid #374151 !important;

    border-radius:12px !important;

}

.stTextInput input:focus,
.stNumberInput input:focus{

    border:1px solid #3B82F6 !important;

    box-shadow:0 0 0 2px rgba(59,130,246,.25) !important;

}

div[data-baseweb="select"]{

    background-color:#1F2937 !important;

    border:1px solid #374151 !important;

    border-radius:12px !important;

}

div[data-baseweb="select"] *{

    color:white !important;

}

/* Placeholder */

input::placeholder{

    color:#94A3B8 !important;

}

/* ---------------- Sidebar ---------------- */

section[data-testid="stSidebar"]{

    background:linear-gradient(
        180deg,
        #0F172A,
        #172554
    ) !important;

    border-right:1px solid #334155;

}

section[data-testid="stSidebar"] *{

    color:white !important;

}

/* ---------------- Info Boxes ---------------- */

div[data-baseweb="notification"]{

    border-left:5px solid #3B82F6;
    border-radius:12px;

}

/* ---------------- Divider ---------------- */

hr{

    border:1px solid #374151;

}

</style>
""", unsafe_allow_html=True)





# =====================================================
# SIDEBAR
# =====================================================

st.sidebar.title("🚚 Freight Cost Prediction")

st.sidebar.markdown("---")

prediction_mode = st.sidebar.radio(
    "Prediction Mode",
    [
        "Single Prediction",
        "Bulk Prediction"
    ]
)

st.sidebar.markdown("---")

st.sidebar.info(
"""
### Instructions

✔ Product Weight → Grams

✔ Dimensions → Centimeters

✔ Price → Brazilian Real (R$)

✔ Latitude / Longitude → Decimal Format

✔ States → Example:
SP, RJ, MG, BA

✔ CSV upload supports Bulk Prediction.
"""
)

st.sidebar.markdown("---")

st.sidebar.subheader("📌 Required Inputs")

st.sidebar.write("💰 Product Price")

st.sidebar.write("⚖️ Product Weight")

st.sidebar.write("📦 Product Dimensions")

st.sidebar.write("📍 Customer Location")

st.sidebar.write("🏪 Seller Location")

st.sidebar.write("🛍️ Product Category")

st.sidebar.write("📅 Purchase Month")

st.sidebar.markdown("---")

st.sidebar.subheader("👨‍💻 Developer")

st.sidebar.write("Hemraj Saini")

st.sidebar.caption("Junior Data Scientist")

st.sidebar.markdown("---")

st.sidebar.caption(
"""
Invoice Intelligence v1.0

Powered by Python • Streamlit • CatBoost
"""
)

# =====================================================
# HEADER
# =====================================================

st.markdown("""
<h1 style='margin-bottom:0'>
🚚 Freight Cost Prediction
</h1>

<p style='font-size:22px;color:#94A3B8'>
AI Powered Shipment Cost Estimation using CatBoost
</p>
""", unsafe_allow_html=True)

st.info(
"""
Estimate shipment freight cost using our trained Machine Learning model.

The application automatically creates advanced engineered features including:

✅ Product Volume

✅ Density

✅ Distance

✅ Same State

✅ Price Per KG

✅ Price Per Volume

✅ Log Transformations

Fill in the required shipment information below.
"""
)

# st.markdown("---")

# st.subheader("📊 Dashboard Overview")

# col1, col2, col3, col4 = st.columns(4)

# with col1:
#     st.metric("🤖 Model","CatBoost")

# with col2:
#     st.metric("📈 Test R²","78.5%")

# with col3:
#     st.metric("⚡ Prediction","< 1 sec")

# with col4:
#     st.metric("🛠 Features","14")

st.markdown("---")

#Shipment Details

if prediction_mode == "Single Prediction":

        st.markdown("---")
        st.subheader("📦 Shipment Details")

        st.caption(
                """
                Please provide shipment information accurately.
                Fields marked below are required for prediction.
                """
        )

        tab1, tab2 = st.tabs([
            "📦 Product Information",
            "🚚 Shipment Information"
        ])

        with tab1:

                col1, col2 = st.columns(2)



                with col1:

                        price = st.number_input("💰 Product Price (R$)",min_value=0.0,value=100.0,help="Enter product selling price.")

                        weight = st.number_input("⚖ Product Weight (grams)",min_value=1.0,value=500.0,help="Weight in grams.")

                        length = st.number_input("📏 Product Length (cm)",min_value=1.0,value=20.0)

                        width = st.number_input("📐 Product Width (cm)",min_value=1.0,value=15.0)

                        height = st.number_input("📦 Product Height (cm)",min_value=1.0,value=10.0)


                with col2:

                        category = st.text_input("🛍 Product Category",placeholder="health_beauty")

                        product_description_lenght=st.number_input("📝 Product Description Length",min_value=0,
                                                                   value=500,step=1,
                                                                   help="Enter the number of characters in the product description.")

                        purchase_month = st.selectbox("📅 Purchase Month",list(range(1,13)))

                        customer_state = st.text_input("🏠 Customer State",placeholder="SP")
                        
                        seller_state = st.text_input("🏪 Seller State",placeholder="RJ")

        with tab2:

                st.subheader("🌍 Shipment Locations")

                st.caption(
                        """
                        Provide customer and seller coordinates.

                        Latitude Example : -23.55

                        Longitude Example : -46.63
                        """
                )

                col1, col2 = st.columns(2)

                with col1:

                        st.subheader("Customer Location")

                        customer_lat = st.number_input("Customer Latitude",value=-23.55)

                        customer_lng = st.number_input("Customer Longitude",value=-46.63)

                with col2:

                        st.subheader("Seller Location")

                        seller_lat = st.number_input("Seller Latitude",value=-22.90)

                        seller_lng = st.number_input("Seller Longitude",value=-43.17)

if prediction_mode == "Single Prediction":

    st.markdown("---")
    st.warning(
"""
⚠ Make sure all shipment details are correct before predicting.

Incorrect dimensions or coordinates may affect prediction quality.
"""
)
    predict_btn = st.button(
        "🚀 Predict Freight Cost",
        use_container_width=True
    )

# =====================================================
# PREDICTION
# =====================================================

if prediction_mode == "Single Prediction":

    if predict_btn:

        # ------------------------------
        # Validation
        # ------------------------------

        if category.strip() == "":

            st.error("❌ Please enter Product Category.")
            st.stop()

        if customer_state.strip() == "":

            st.error("❌ Please enter Customer State.")
            st.stop()

        if seller_state.strip() == "":

            st.error("❌ Please enter Seller State.")
            st.stop()

        # ------------------------------
        # Create Input DataFrame
        # ------------------------------

        data = pd.DataFrame({

                    "price": [price],

                    "product_weight_g": [weight],

                    "product_length_cm": [length],

                    "product_width_cm": [width],

                    "product_height_cm": [height],

                    "customer_lat": [customer_lat],

                    "customer_lng": [customer_lng],

                    "seller_lat": [seller_lat],

                    "seller_lng": [seller_lng],

                    "product_category_name": [category],

                    "product_description_lenght":[product_description_lenght],

                    "customer_state": [customer_state.upper()],

                    "seller_state": [seller_state.upper()],

                    "purchase_month": [purchase_month]

        })

       

        # ------------------------------
        # Prediction
        # ------------------------------

        result = predictor.predict(data)

        prediction = result.loc[0, "Predicted_Freight_Cost"]

        distance = result.loc[0, "distance_km"]

        # ------------------------------
        # RESULT DASHBOARD
        # ------------------------------

        st.markdown("---")

        st.subheader("📊 Prediction Result")

        col1, col2, col3, col4 = st.columns(4)

        with col1:
                
                st.metric("💰 Estimated Freight",f"R$ {prediction:.2f}")

        with col2:
                
                st.metric("📍 Distance",f"{distance:.1f} km")

        with col3:
                st.metric("📦 Product Volume",f"{result.loc[0,'product_volume_cm3']:.0f} cm³")

        with col4:
    
                st.metric("⚖ Density",f"{result.loc[0,'density']:.4f}")

        st.markdown("### 🚚 Shipment Summary")

        col1, col2 = st.columns(2)

        with col1:

                st.success(
                        
                        f"""
                        **Customer State**
                        {customer_state.upper()}
                        **Seller State**
                        {seller_state.upper()}
                        """
                )

        with col2:

                shipment_type = ("🟢 Same State"
                                 if result.loc[0,"same_state"] == 1
                                else "🔴 Different State"
                )

        st.info(
                f"""
                **Shipment Type**

                {shipment_type}

                **Purchase Month**
        
                {purchase_month}
                """
        )

        st.markdown("---")
# =====================================================
# SHIPMENT SUMMARY
# =====================================================

        summary = pd.DataFrame({

                "Feature": [

                "Product Price",
                "Weight",
                "Product Volume",
                "Density",
                "Purchase Month",
                "Customer State",
                "Seller State"

        ],

                "Value": [

                        f"R$ {price:.2f}",
                        f"{weight:.0f} g",
                        f'{result.loc[0, "product_volume_cm3"]:.2f} cm³',
                        f'{result.loc[0, "density"]:.4f}',
                        purchase_month,
                        customer_state.upper(),
                        seller_state.upper()

                    ]

        })

        st.dataframe(
            summary,
            use_container_width=True,
            hide_index=True
        )
# =====================================================
# BUSINESS INSIGHT
# =====================================================

        st.info(
f"""
### 📊 Business Insight

Estimated Freight Cost : **R$ {prediction:.2f}**

Distance : **{result.loc[0, "distance_km"]:.2f} km**

Same State Shipment :
**{"Yes" if result.loc[0, "same_state"] == 1 else "No"}**

"""
)


# =====================================================
# BULK PREDICTION
# =====================================================

elif prediction_mode == "Bulk Prediction":

        st.header("📁 Bulk Freight Cost Prediction")

        st.write(
            """
        Upload a CSV file containing shipment information.

        The model will automatically predict freight cost for
        all records.

        Before uploading, download the sample CSV to understand
        the required format.
        """
        )

        st.markdown("---")

        sample_df = pd.DataFrame({

            "price":[120.50],

            "product_weight_g":[800],

            "product_length_cm":[25],

            "product_width_cm":[18],

            "product_height_cm":[10],

            "customer_lat":[-23.55],

            "customer_lng":[-46.63],

            "seller_lat":[-22.90],

            "seller_lng":[-43.17],

            "product_category_name":[
                        "health_beauty"
                        ],
            "product_description_lenght":[287],

            "customer_state":["SP"],

            "seller_state":["RJ"],

            "purchase_month":[6]

        })

        st.download_button(

            label="📥 Download Sample CSV",

            data=sample_df.to_csv(index=False),

            file_name="sample_input.csv",

            mime="text/csv"

        )

        uploaded_file = st.file_uploader(

                    "Upload CSV File",

                    type=["csv"],
        
                    help="""
                Upload a CSV containing shipment information.
                """
                )

        required_columns = [

            "price",

            "product_weight_g",

            "product_length_cm",

            "product_width_cm",

            "product_height_cm",

            "customer_lat",

            "customer_lng",

            "seller_lat",

            "seller_lng",

            "product_category_name",
        
            "product_description_lenght",

            "customer_state",

            "seller_state",

            "purchase_month"

        ]


        if uploaded_file is not None:

            df = pd.read_csv(uploaded_file)

            st.success("✅ File Uploaded Successfully")

            st.write(f"Records Found: {len(df)}")

            missing_columns = [
                col for col in required_columns
                if col not in df.columns
            ]

            if missing_columns:
                st.error(f"❌ Missing Columns: {missing_columns}")
                st.stop()

            st.success("✅ All Required Columns Found")

            # Preview
            st.subheader("📋 Data Preview")
            st.dataframe(df.head(), use_container_width=True)

            # Summary
            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric("Rows", len(df))

            with col2:
                st.metric("Columns", len(df.columns))

            with col3:
                st.metric("Missing Values", int(df.isna().sum().sum()))

            st.info("✅ Dataset validation completed.")
            
            predict_bulk = st.button(
                "🚀 Predict Bulk Freight Cost",
                use_container_width=True
            )
# =====================================================
# BULK PREDICTION LOGIC
# =====================================================

            if predict_bulk:
                    

                    
                # ---------------------------------
                # Professional Loading Animation
                # ---------------------------------

                loading_text = st.empty()

                progress = st.progress(0)

                steps = [
                        "🚚 Preparing shipment data...",
                        "🧹 Cleaning uploaded dataset...",
                        "⚙️ Creating engineered features...",
                        "🤖 Running CatBoost prediction model...",
                        "📊 Generating analytics dashboard...",
                        "✅ Finalizing prediction results..."
                ]

                for i, step in enumerate(steps):

                        loading_text.info(step)

                        progress.progress(int((i + 1) / len(steps) * 100))

                        time.sleep(0.4)

                        loading_text.empty()

                        progress.empty()

        # ---------------------------------
        # Features used by Model
        # ---------------------------------

                result = predictor.predict(df)

        # ---------------------------------
        # Prediction
        # ---------------------------------


                st.success("✅ Bulk Prediction Completed Successfully!")

                # ==========================================
                # ANALYTICS TABS
                # ==========================================

                overview_tab, analytics_tab = st.tabs(
                        ["📋 Overview","📊 Analytics"]
                        )
                with overview_tab:

                        st.subheader("Prediction Preview")

                        st.dataframe(result.head(20),use_container_width=True)

                        st.info(
                                f"""
                                Total Predictions Generated : {len(result)}
                                """
                        )
                with analytics_tab:

                        st.subheader("📊 Prediction Analytics")

                        # -----------------------------
                        # Row 1
                        # -----------------------------

                        col1, col2 = st.columns(2)

                        with col1:

                                fig = px.histogram(result,x="Predicted_Freight_Cost",nbins=30,title="Freight Cost Distribution")

                                st.plotly_chart(fig, use_container_width=True)

                        with col2:

                                fig = px.scatter(result,x="product_weight_g",y="Predicted_Freight_Cost",
                                                 color="Predicted_Freight_Cost",title="Weight vs Freight Cost")

                                st.plotly_chart(fig, use_container_width=True)

                        # -----------------------------
                        # Row 2
                        # -----------------------------

                        col3, col4 = st.columns(2)

                        with col3:

                                fig = px.scatter(result,x="price",y="Predicted_Freight_Cost",
                                                 color="Predicted_Freight_Cost",title="Price vs Freight Cost")

                                st.plotly_chart(fig, use_container_width=True)

                        with col4:

                                monthly = (result.groupby("purchase_month")["Predicted_Freight_Cost"].mean().reset_index())

                                fig = px.line(monthly,x="purchase_month",y="Predicted_Freight_Cost",
                                              markers=True,title="Average Freight by Month")

                                st.plotly_chart(fig, use_container_width=True)

                        # -----------------------------
                        # Row 3
                        # -----------------------------

                        col5, col6 = st.columns(2)

                        with col5:

                                category = (
                                        
                                        result.groupby("product_category_name")["Predicted_Freight_Cost"]
                                        .mean()
                                        .sort_values(ascending=False)
                                        .head(10)
                                        .reset_index()
                                )

                                fig = px.bar(category,x="product_category_name",
                                             y="Predicted_Freight_Cost",title="Top Product Categories")

                                st.plotly_chart(fig, use_container_width=True)

                        with col6:

                                state = (
                                        result.groupby("customer_state")["Predicted_Freight_Cost"]
                                        .mean()
                                        .sort_values(ascending=False)
                                        .head(10)
                                        .reset_index()
                                )

                                fig = px.bar(state,x="customer_state",
                                             y="Predicted_Freight_Cost",
                                             title="Average Freight by Customer State"
                                            )

                                st.plotly_chart(fig, use_container_width=True)

                        # -----------------------------
                        # Top 10 Shipments
                        # -----------------------------

                        st.subheader("🏆 Highest Freight Shipments")

                        top10 = (result.sort_values(by="Predicted_Freight_Cost",ascending=False).head(10))

                        st.dataframe(top10,use_container_width=True)
        # =====================================================
        # SUMMARY DASHBOARD
        # =====================================================

                st.markdown("---")

                st.subheader("📊 Prediction Summary")

                avg_cost = result["Predicted_Freight_Cost"].mean()

                max_cost = result["Predicted_Freight_Cost"].max()

                min_cost = result["Predicted_Freight_Cost"].min()

                total_cost = result["Predicted_Freight_Cost"].sum()

                col1, col2, col3, col4 = st.columns(4)

                with col1:

                    st.metric("💰 Average Freight",f"R$ {avg_cost:.2f}")

                with col2:

                    st.metric("📈 Maximum Freight",f"R$ {max_cost:.2f}")

                with col3:

                    st.metric("📉 Minimum Freight",f"R$ {min_cost:.2f}")

                with col4:

                    st.metric("📦 Total Freight",f"R$ {total_cost:.2f}")

        
        # =====================================================
        # DOWNLOAD RESULT
        # =====================================================

                st.markdown("---")

                csv = result.to_csv(index=False).encode("utf-8")

                st.download_button(

                    label="📥 Download Prediction CSV",

                    data=csv,

                    file_name="freight_prediction_results.csv",

                    mime="text/csv",

                    use_container_width=True

                )

        # =====================================================
        # MODEL INFORMATION
        # =====================================================

                st.markdown("---")

                with st.expander("ℹ️ Model Information"):

                    st.write("""
### CatBoost Freight Cost Prediction

**Dataset**
- Olist Brazilian E-Commerce Dataset

**Algorithm**
- CatBoost Regressor

**Model Performance**

- Test R² : **78.51%**
- Cross Validation R² : **77.46%**

**Automatic Features**

- Product Volume
- Density
- Distance
- Same State
- Price Per KG
- Price Per Volume
- Log Weight
- Log Volume

This application automatically generates engineered features
before making predictions.
""")

        # =====================================================
        # FOOTER
        # =====================================================

                st.markdown("---")

                st.caption(
"""
Invoice Intelligence

Freight Cost Prediction Module

Developed using

• Python
• Streamlit
• Scikit-Learn
• CatBoost
• Machine Learning

© 2026 Hemraj Saini
"""
        )





