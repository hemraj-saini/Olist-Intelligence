import streamlit as st

# ---------------------------------------------------
# Page Configuration
# ---------------------------------------------------

st.set_page_config(
    page_title="Invoice Intelligence",
    page_icon="📦",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>

/* -----------------------------
   Hide Streamlit Default UI
------------------------------*/

#MainMenu,
header,
footer{
    visibility:hidden;
}

/* -----------------------------
   App Background
------------------------------*/

.stApp{
    background:#111827;
}

/* -----------------------------
   Main Container
------------------------------*/

.block-container{
    padding:2rem 3rem;
}

/* -----------------------------
   Sidebar
------------------------------*/

section[data-testid="stSidebar"]{
    background:linear-gradient(180deg,#0F172A,#172554);
    border-right:1px solid #334155;
}

section[data-testid="stSidebar"] *{
    color:white !important;
}

/* -----------------------------
   Headings
------------------------------*/

h1{
    font-size:3rem;
    font-weight:800;
    color:white;
}

h2{
    color:white;
    font-weight:700;
}

h3{
    color:#E5E7EB;
}

/* -----------------------------
   Paragraph
------------------------------*/

p{
    color:#CBD5E1;
    font-size:17px;
}

/* -----------------------------
   Cards
------------------------------*/

div[data-testid="stVerticalBlock"] > div{
    border-radius:14px;
}

/* -----------------------------
   Info / Success / Warning
------------------------------*/

div[data-baseweb="notification"]{

    border-radius:12px;
    border-left:5px solid #3B82F6;

}

/* -----------------------------
   Metric Cards
------------------------------*/

div[data-testid="metric-container"]{

    background:#1F2937;

    border:1px solid #374151;

    border-radius:14px;

    padding:18px;

    box-shadow:0 8px 20px rgba(0,0,0,.20);

}

/* -----------------------------
   Buttons
------------------------------*/

.stButton>button{

    width:100%;

    height:52px;

    border:none;

    border-radius:12px;

    background:#2563EB;

    color:white;

    font-weight:600;

    transition:.3s;

}

.stButton>button:hover{

    background:#1D4ED8;

    transform:translateY(-2px);

}

/* -----------------------------
   Expanders
------------------------------*/

.streamlit-expanderHeader{

    font-size:17px;

    font-weight:600;

}

/* -----------------------------
   Divider
------------------------------*/

hr{

    border:1px solid #374151;

}

/* -----------------------------
   Scrollbar
------------------------------*/

::-webkit-scrollbar{
    width:8px;
}

::-webkit-scrollbar-thumb{

    background:#475569;

    border-radius:10px;

}

::-webkit-scrollbar-track{

    background:#111827;

}

</style>
""", unsafe_allow_html=True)



# ---------------------------------------------------
# Sidebar
# ---------------------------------------------------

st.sidebar.title("📦 Invoice Intelligence")

st.sidebar.success("Machine Learning Platform")

st.sidebar.markdown("---")

st.sidebar.info(
"""
### Available Modules

✅ Freight Cost Prediction

🚧 Delivery Time Prediction

🚧 Invoice Flagging

🚧 Inventory Demand Forecasting

🚧 Business Dashboard
"""
)

st.sidebar.markdown("---")

st.sidebar.write("Developed using")

st.sidebar.write("🐍 Python")

st.sidebar.write("🤖 Machine Learning")

st.sidebar.write("⚡ Streamlit")

st.sidebar.write("🗄 SQL")

# ---------------------------------------------------
# Main Header
# ---------------------------------------------------

st.title("📦 Invoice Intelligence")

st.subheader("AI Powered Supply Chain Analytics")

st.markdown("---")

st.write(
"""
Welcome to **Invoice Intelligence**.

This platform helps businesses estimate logistics costs,
analyze shipments and automate supply chain analytics using
Machine Learning models.

Choose any module from the left sidebar.
"""
)

# ---------------------------------------------------
# Features
# ---------------------------------------------------

st.header("🚀 Platform Features")

col1, col2 = st.columns(2)

with col1:

    st.success("🚚 Freight Cost Prediction")

    st.write(
    """
Predict shipment freight cost using
Machine Learning.
"""
    )

    st.info("Status : Ready")

with col2:

    st.warning("🚛 Delivery Time Prediction")

    st.write(
    """
Estimate delivery time for customer orders.
"""
    )

    st.info("Status : Coming Soon")

col3, col4 = st.columns(2)

with col3:

    st.warning("📄 Invoice Flagging")

    st.write(
    """
Detect suspicious invoices using AI.
"""
    )

    st.info("Status : Coming Soon")

with col4:

    st.warning("📦 Inventory Forecasting")

    st.write(
    """
Forecast inventory demand using
Machine Learning.
"""
    )

    st.info("Status : Coming Soon")

# ---------------------------------------------------
# Why Use
# ---------------------------------------------------

st.markdown("---")

st.header("💡 Why Use Invoice Intelligence?")

col1, col2, col3 = st.columns(3)

with col1:

    st.metric("Models", "4+")

with col2:

    st.metric("Prediction", "Real-Time")

with col3:

    st.metric("Accuracy", "78%+")

# ---------------------------------------------------
# Technologies
# ---------------------------------------------------

st.markdown("---")

st.header("🛠 Technologies")

st.write(
"""
• Python

• Pandas

• NumPy

• Scikit-Learn

• CatBoost

• XGBoost

• LightGBM

• SQL

• Streamlit
"""
)

# ---------------------------------------------------
# Footer
# ---------------------------------------------------

st.markdown("---")

st.caption(
"""
Invoice Intelligence

Machine Learning based Logistics Analytics Platform

Dataset :
Olist Brazilian E-Commerce Dataset
"""
)