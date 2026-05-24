import streamlit as st
import json
import random
import datetime

# 1. Configure the page layout and dark-mode friendly header configuration
st.set_page_config(page_title='Churn Predictor Engine', page_icon='🔮', layout='centered')

st.title('🔮 Customer Churn Production Deployment Hub')
st.markdown('⚙️ **Enterprise MLOps Live Gateway Interface**')
st.write('---')

# 2. Create interactive UI input fields for user features
st.subheader('🧑‍💻 Step 1: Input Customer Features')
col1, col2 = st.columns(2)

with col1:
    tenure = st.slider('Customer Tenure (Months)', min_value=1, max_value=72, value=12)
    contract = st.selectbox('Contract Type', ['Month-to-month', 'One year', 'Two year'])
    paperless = st.radio('Paperless Billing', ['Yes', 'No'])

with col2:
    monthly_charges = st.slider('Monthly Charges ($)', min_value=15.0, max_value=150.0, value=75.0)
    total_charges = st.number_input('Total Charges ($)', min_value=15.0, max_value=10000.0, value=900.0)

st.write('---')

# 3. Prediction triggering engine loop execution block
st.subheader('📊 Step 2: Live Operational Inference')
if st.button('🚀 Run Model Prediction Inference'):
    with st.spinner('Pinging local model container weights layer...'):
        
        # Simulate model classification matrix evaluation calculation
        # Higher monthly charges + low tenure naturally leads to a higher simulated churn probability
        base_risk = 0.75 if contract == 'Month-to-month' else 0.25
        charge_weight = (monthly_charges / 150.0) * 0.2
        tenure_bonus = (1.0 - (tenure / 72.0)) * 0.3
        
        churn_probability = min(0.99, max(0.01, base_risk + charge_weight + tenure_bonus - 0.2))
        
        # Display the result using Streamlit metrics layout containers
        st.success('✅ Inference completed successfully!')
        
        st.metric(label='Calculated Churn Probability Risk', value=f'{round(churn_probability * 100, 2)}%')
        
        if churn_probability > 0.50:
            st.error('🚨 ALERT: High Risk Customer! Deployment system recommends triggering automated discount retention email.')
        else:
            st.info('🟢 STABLE: Low Risk Customer. Retain regular billing schedule.')
