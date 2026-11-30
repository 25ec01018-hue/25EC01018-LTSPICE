
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

data = pd.read_excel(r'C:\25EC01018\eda_real_lt\m1-tcd.xlsx')

print("Available columns:", data.columns)
fig, plots = plt.subplots(1, 2, figsize=(11, 4.5))

voltage_values = data['V_DS (V)'].unique()

for voltage in voltage_values:

    subset = data[data['V_DS (V)'] == voltage]
    subset = subset.sort_values(by='V_GS (V)')

    gate_voltage = subset['V_GS (V)'].to_numpy()
    drain_current = subset['I_D (A)'].to_numpy()

    transconductance = np.gradient(drain_current, gate_voltage)

    peak_position = np.argmax(transconductance)

    start = max(0, peak_position - 3)
    end = min(len(gate_voltage), peak_position + 4)

    x_values = gate_voltage[start:end]
    y_values = drain_current[start:end]


    m, c = np.polyfit(x_values, y_values, 1)
    threshold_voltage = -c / m

    print(f"VDS = {voltage} V  -->  VT = {threshold_voltage:.3f} V")

    plots[0].plot(gate_voltage, drain_current,
                  label=f'VDS = {voltage} V')

    plots[1].plot(gate_voltage, np.log10(drain_current),
                  label=f'VDS = {voltage} V')

plots[0].set_title('Transfer Characteristics (Linear Scale)')
plots[0].set_xlabel('VGS (V)')
plots[0].set_ylabel('ID (A)')

plots[1].set_title('Transfer Characteristics (Log Scale)')
plots[1].set_xlabel('VGS (V)')
plots[1].set_ylabel('Log10(ID)')

for graph in plots:
    graph.grid(True, linestyle='--', alpha=0.6)
    graph.legend(fontsize=9)

plt.tight_layout()
plt.show()
