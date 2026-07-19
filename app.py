import streamlit as st
import joblib
import pandas as pd

model = joblib.load('lr.pkl')

st.title('⚡ ELECTRICITY BILL ESTIMATION APP')

UNITS = st.number_input(
    'TOTAL UNITS',
    min_value=25,
    max_value=1000,
    value=500
)

PER_UNITS_PRICE = st.number_input(
    'UNIT PRICE',
    min_value=0.0,
    max_value=50.0
)

YEAR = st.number_input(
    'YEAR',
    min_value=1990,
    max_value=2030
)

if st.button('Predict Bill'):

    input_data = pd.DataFrame(
        [[UNITS, PER_UNITS_PRICE, YEAR]],
        columns=['UNITS', 'PER UNITS PRICE', 'YEAR']
    )

    prediction = model.predict(input_data)

    st.success(
        f'Estimated Bill: {prediction[0]:,.2f}'
    )
