
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

data = pd.read_excel(r'C:\25EC01018\eda_real_lt\q4_id_vgs_vds_1p1V.xlsx')

fig, graph = plt.subplots(figsize=(10, 6))

current_columns = [
    'I_D default (A)',
    'I_D ua=ub=0 (A)',
    'I_D vsat x100 (A)'
]

for column in current_columns:
    grouped_data = data.groupby('V_DS (V)')

    for voltage, values in grouped_data:
        values = values.sort_values(by='V_GS (V)')

        gate = values['V_GS (V)'].to_numpy()
        drain = values[column].to_numpy()

        slope_values = np.gradient(drain, gate)
        maximum = np.argmax(slope_values)

        first = max(0, maximum - 3)
        last = min(len(gate), maximum + 4)

        selected_gate = gate[first:last]
        selected_current = drain[first:last]

        a, b = np.polyfit(selected_gate, selected_current, 1)

        threshold = -b / a

        print(f"{column}: VDS = {voltage} V, VT = {threshold:.3f} V")

        graph.plot(
            gate,
            drain,
            linewidth=1,
            label=f'$V_{{DS}}$ = {voltage} V, {column}'
        )

graph.set_title('MOSFET Transfer Characteristics', fontweight='bold')
graph.set_xlabel('$V_{GS}$ (V)')
graph.set_ylabel('$I_D$ (A)')
graph.grid(True, linestyle='--', alpha=0.6)
graph.legend(fontsize=9)

plt.tight_layout()
plt.savefig('q4_1.1_V.png', dpi=300)
plt.show()