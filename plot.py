import pandas as pd
import matplotlib.pyplot as plt

# Data
data = {
    'Sample_01': [437, 62.2, 68.63],
    'Sample_02': [933, 36.63, 67.06],
    'Sample_03': [1026, 33.71, 68.59],
    'Sample_04': [1081, 39.48, 67.34]
}

df = pd.DataFrame(
    data,
    index=['Energy Storage Cost ($/kWh)', 'Energy Density (kJ/m3)', 'Melting Point (°C)']
)

# Plot
fig, axes = plt.subplots(3, 1, figsize=(8, 12))

# Subplot 1: Cost per storage
axes[0].bar(df.columns, df.loc['Energy Storage Cost ($/kWh)'], color='skyblue')
axes[0].set_title('Cost per StoragLe (USD/kWh)')
axes[0].set_ylabel('USD/kWh')

# Subplot 2: Energy Density
axes[1].bar(df.columns, df.loc['Energy Density (kJ/m3)'], color='lightgreen')
axes[1].set_title('Energy Density')
axes[1].set_ylabel('kJ/m3')

# Subplot 3: Melting Point
axes[2].bar(df.columns, df.loc['Melting Point (°C)'], color='salmon')
axes[2].set_title('Melting Point')
axes[2].set_ylabel('°C')

plt.tight_layout()
plt.show()



