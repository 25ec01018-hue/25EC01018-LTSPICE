
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

data = pd.read_excel(r'C:\25EC01018\eda_real_lt\id_vgs_q6.xlsx')
print(data.columns.tolist())

fig, graph = plt.subplots(figsize=(10, 6))

current_types = ['I_D (A)tcad', 'I_D (A)']

for current_name in current_types:
    for voltage, subset in data.groupby('V_DS (V)'):

        subset = subset.sort_values(by='V_GS (V)')

        gate_voltage = subset['V_GS (V)'].to_numpy()
        drain_current = subset[current_name].to_numpy()

        gm_values = np.gradient(drain_current, gate_voltage)
        peak_index = np.argmax(gm_values)

        start_index = max(peak_index - 3, 0)
        end_index = min(peak_index + 4, len(gate_voltage))

        selected_vgs = gate_voltage[start_index:end_index]
        selected_id = drain_current[start_index:end_index]

        slope, intercept = np.polyfit(selected_vgs, selected_id, 1)
        threshold = -intercept / slope

        print(f"{current_name}: VDS = {voltage} V, VT = {threshold:.3f} V")

        graph.plot(
            gate_voltage,
            drain_current,
            linewidth=1,
            label=f'$V_{{DS}}$ = {voltage} V, {current_name} at 0.4 V'
        )

graph.set_title('MOSFET Transfer Characteristics', fontweight='bold')
graph.set_xlabel('$V_{GS}$ (V)')
graph.set_ylabel('$I_D$ (A)')
graph.grid(True, linestyle='--', alpha=0.6)
graph.legend(fontsize=9)

plt.tight_layout()
plt.savefig('q6_id_vgs.png', dpi=300)
plt.show()
