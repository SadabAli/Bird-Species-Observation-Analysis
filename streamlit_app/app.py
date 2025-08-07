import streamlit as st
import pandas as pd
import plotly.express as px
import seaborn as sns
import matplotlib.pyplot as plt

# Load cleaned data
data = pd.read_csv(r"C:\Users\alisa\OneDrive\Desktop\Bird-Species-Observation-Analysis\Processed Data\cleaned_bird_observations.csv")

st.title("Bird Species Observation Analysis Dashboard")

# Most Commonly Observed Species
st.header("Most Commonly Observed Species")
species_counts = data['Common_Name'].value_counts().nlargest(15).reset_index()
species_counts.columns = ['Common_Name', 'Count']
fig1 = px.bar(species_counts, x='Common_Name', y='Count', title='Top 15 Most Observed Bird Species')
st.plotly_chart(fig1)

# Temperature Distribution
st.header("Temperature Distribution During Observations")
fig2 = px.histogram(data, x='Temperature', nbins=30, title='Temperature Distribution')
st.plotly_chart(fig2)

# Sky Conditions
st.header("Sky Conditions During Observations")
sky_counts = data['Sky'].value_counts().reset_index()
sky_counts.columns = ['Sky Condition', 'Count']
fig3 = px.pie(sky_counts, names='Sky Condition', values='Count', title='Sky Condition Distribution')
st.plotly_chart(fig3)

# Sex Distribution
st.header("Sex Distribution of Observed Birds")
sex_counts = data['Sex'].value_counts().reset_index()
sex_counts.columns = ['Sex', 'Count']
fig4 = px.bar(sex_counts, x='Sex', y='Count', title='Observed Bird Sex Distribution')
st.plotly_chart(fig4)

# Disturbance Analysis
st.header("Environmental Disturbance Observations")
disturbance_counts = data['Disturbance'].value_counts().reset_index()
disturbance_counts.columns = ['Disturbance', 'Count']
fig5 = px.bar(disturbance_counts, x='Disturbance', y='Count', title='Disturbance Observed During Visits')
st.plotly_chart(fig5)

# Location Type Distribution
st.header("Number of Plots by Location Type")
location_counts = data['Location_Type'].value_counts().reset_index()
location_counts.columns = ['Location_Type', 'Count']
fig6 = px.bar(location_counts, x='Location_Type', y='Count', title='Plot Distribution by Location Type')
st.plotly_chart(fig6)

# Heatmap
st.header("Heatmap of Numerical Feature Correlations")
numeric_cols = data.select_dtypes(include='number')
corr = numeric_cols.corr()

plt.figure(figsize=(10, 6))
sns.heatmap(corr, annot=True, cmap='coolwarm', fmt=".2f")
st.pyplot(plt.gcf())
