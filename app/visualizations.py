import matplotlib.pyplot as plt
import streamlit as st

def show_pie_chart(expenses):
    labels = list(expenses.keys())
    values = list(expenses.values())
    fig, ax = plt.subplots()
    ax.pie(values, labels=labels, autopct="%1.1f%%", startangle=90)
    ax.axis("equal")
    st.pyplot(fig)

def show_bar_chart(expenses):
    labels = list(expenses.keys())
    values = list(expenses.values())
    fig, ax = plt.subplots()
    ax.bar(labels, values)
    plt.xticks(rotation=45)
    st.pyplot(fig)


    
