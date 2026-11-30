
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

transfer_data = pd.read_excel(r'C:\25EC01018\eda_real_lt\Q5_id_vgs_rdsw.xlsx')
output_data = pd.read_excel(r'C:\25EC01018\eda_real_lt\Q5_id_vds_rdsw.xlsx')

print(transfer_data.columns)
print(output_data.columns)

fig, axes = plt.subplots(1, 2, figsize=(16, 6))

for resistance, subset in transfer_data.groupby('RDSW (ohm.um)'):

    for voltage, rows in subset.groupby('V_DS (V)'):

        rows = rows.sort_values(by='V_GS (V)')

        gate_voltage = rows['V_GS (V)'].to_numpy()
        current = rows['I_D (A)'].to_numpy()

        gm_value = np.gradient(current, gate_voltage)
        peak = np.argmax(gm_value)

        start = max(0, peak - 3)
        stop = min(len(gate_voltage), peak + 4)

        gate_points = gate_voltage[start:stop]
        current_points = current[start:stop]

        m, c = np.polyfit(gate_points, current_points, 1)
        threshold_voltage = -c / m

        print(f"RDSW = {resistance} ohm.um, VDS = {voltage} V, VT = {threshold_voltage:.3f} V")

        axes[0].plot(
            gate_voltage,
            current,
            linewidth=1,
            label=f'VDS = {voltage} V, RDSW = {resistance}'
        )

axes[0].set_title('Transfer Characteristics for Different RDSW', fontweight='bold')
axes[0].set_xlabel('$V_{GS}$ (V)')
axes[0].set_ylabel('$I_D$ (A)')
axes[0].grid(True, linestyle='--', alpha=0.6)
axes[0].legend(fontsize=9)


for resistance, subset in output_data.groupby('RDSW (ohm.um)'):

    for gate_value, rows in subset.groupby('V_GS (V)'):

        rows = rows.sort_values(by='V_DS (V)')

        axes[1].plot(
            rows['V_DS (V)'],
            rows['I_D (A)'],
            linewidth=1,
            label=f'VGS = {gate_value} V, RDSW = {resistance}'
        )

axes[1].set_title('MOSFET Output Characteristics', fontsize=14, fontweight='bold', pad=15)
axes[1].set_xlabel('Drain-to-Source Voltage, $V_{DS}$ (V)', fontsize=12)
axes[1].set_ylabel('Drain Current, $I_D$ (A)', fontsize=12)
axes[1].legend(title='Gate-Source Voltage', title_fontsize=11, loc='upper left', fontsize=9)
axes[1].grid(True, linestyle='--', alpha=0.6)

plt.tight_layout()
plt.savefig('Q5_RDSW_characteristics.png', dpi=300)
plt.show()
