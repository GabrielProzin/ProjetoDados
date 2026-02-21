import streamlit as st
import pandas as pd
import plotly.express as px

df = pd.read_csv("C:\ProjetoDados\data\health_fitness_dataset.csv")

first_id = df[df['participant_id'] == 1]
print(first_id)

print(df.describe())