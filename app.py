import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

def z_score(arr):
    return (arr - np.mean(arr)) / np.std(arr)

def plot_laufdaten(df):
    # Datum in datetime umwandeln
    df['datums'] = pd.to_datetime(df['date'], format="%d-%m-%Y")
    df = df.sort_values(by="datums")

    for col in ['distanz_km', 'pace', 'avg_hf']:
        df[f"{col}_z"] = z_score(df[col])

    plt.figure(figsize=(10, 5))
    plt.plot(df['datums'], df['distanz_km_z'], label='Distanz (Z)')
    plt.plot(df['datums'], df['pace_z'], label='Pace (Z)')
    plt.plot(df['datums'], df['avg_hf_z'], label='Avg HF (Z)')
    plt.axhline(0, color='gray', linestyle='--')
    plt.title("Z-Scores über Zeit")
    plt.legend()
    plt.grid(True)
    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.show()
