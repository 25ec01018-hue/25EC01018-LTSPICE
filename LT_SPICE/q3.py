import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

excel_file = r'C:\25EC01018\eda_real_lt\q3_id_vgs_p.xlsx'
data = pd.read_excel(excel_file)

print("Column names:", data.columns)

plt.figure(figsize=(10, 6))

for gate_voltage, rows in data.groupby('V_GS (V)'):
    rows = rows.sort_values('V_DS (V)')

    plt.plot(
        rows['V_DS (V)'],
        rows['I_D (mA)'],
        linewidth=1,
        label=f'$V_{{GS}}$ = {gate_voltage} V'
    )

plt.title('MOSFET Output Characteristics',
          fontsize=14, fontweight='bold')
plt.xlabel('Drain-to-Source Voltage, $V_{DS}$ (V)', fontsize=12)
plt.ylabel('Drain Current, $I_D$ (mA)', fontsize=12)
plt.legend(title='Gate Voltage', loc='upper left')
plt.grid(linestyle='--', alpha=0.6)
plt.tight_layout()
plt.savefig('q3_id_vds.png', dpi=300)
plt.show()

plt.figure(figsize=(10, 6))

for gate_voltage, rows in data.groupby('V_GS (V)'):
    rows = rows.sort_values('V_DS (V)')

    drain_voltage = rows['V_DS (V)'].to_numpy()
    current = rows['I_D (mA)'].to_numpy()

    conductance = np.gradient(current, drain_voltage)

    plt.plot(
        drain_voltage,
        conductance,
        linewidth=1,
        label=f'$V_{{GS}}$ = {gate_voltage} V'
    )

plt.title('Differential Output Conductance',
          fontsize=14, fontweight='bold')
plt.xlabel('Drain-to-Source Voltage, $V_{DS}$ (V)', fontsize=12)
plt.ylabel('Output Conductance, $g_d$ (mS)', fontsize=12)
plt.legend(title='Gate Voltage', loc='upper right')
plt.grid(linestyle='--', alpha=0.6)
plt.tight_layout()
plt.savefig('q3_outconductance.png', dpi=300)
plt.show()
