import streamlit as st
import pandas as pd
import joblib


model=joblib.load("fraud detection.pkl")

st.title("Fraud detection  prediction app ")
st.markdown("please enter the transaction detail & use the prediction button")
st.divider()


transaction_type = st.selectbox("Transaction type",["PAYMENT","TRANSFER","CASH_OUT","DEPOSITE"])
amount= st.number_input("Amount",min_value=0.0, value=1000.0)
oldbalanceOrg= st.number_input("Old Balance (sender)",min_value=0.0, value=10000.0)
newbalanceOrig=st.number_input("New balance (sender)",min_value=0.0,value=9000.0)
oldbalanceDest=st.number_input("Old balance (receiver)",min_value=0.0,value=0.0)
newbalannceDest=st.number_input("New balance (receiver)",min_value=0.0,value=0.0)

if st.button("predict"):
    input_data=pd.DataFrame([{  
        "type": transaction_type,
        "amount": amount,
        "oldbalanceOrg": oldbalanceOrg,
        "newbalannceOrig":newbalanceOrig, 
        "oldbalanceDest":oldbalanceDest,
        "newbalanceDest":newbalannceDest
    }])

    prediction=model.predict(input_data)[0]

    st.subheader(f"prediction :'{int(prediction)}'")

    if prediction ==1:
        st.error("this transaction can be fraud")
    else:
        st.success("this transactionn looks like it is not fraud")