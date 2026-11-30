import pandas as pd,numpy as np ,matplotlib.pyplot as plt
dft =pd.read_excel(r'C:\25EC01018\eda_real_lt\q2_id_vgs_p.xlsx')
print(dft.columns)
fig, ax=plt.subplots(1,2,figsize=(11,4.2))
for v_ds,g in dft.groupby('V_DS (V)'):
 g=g.sort_values('V_GS (V)')
 gm=np.gradient(g['I_D (mA)'],g['V_GS (V)'])

 idx_max=np.argmax(gm)
 vgs_window=g['V_GS (V)'].iloc[idx_max-3 : idx_max+4].values
 id_window=g['I_D (mA)'].iloc[idx_max-3:idx_max+4].values

 slope,intercept=np.polyfit(vgs_window,id_window,1)

 v_t=-intercept /slope
 print(f"For V_DS ={v_ds}V,Estimated V_T={v_t:.3f}V")

 ax[0].plot(g['V_GS (V)'],g['I_D (mA)'],linewidth=1,label=f'$V_{{DS}}$={v_ds} V')
 ax[1].plot(g['V_GS (V)'],np.log10(g['I_D (mA)']),linewidth=1,label=f'$V_{{DS}}$={v_ds} V')

 ax[0].set_title('Tranfer characteristics linear',fontweight='bold')
 ax[0].set_xlabel('$V_{GS}$ (V)');ax[0].set_ylabel('$I_D$ (mA)')
 ax[1].set_title('Tranfer characteristics logarithmic',fontweight='bold')
 ax[1].set_xlabel('$V_{GS}$ (V)');ax[1].set_ylabel('$\\log_{10}(I_D)$ (mA)')

 for a in ax:
  a.grid(True,linestyle='--',alpha=0.6)
  a.legend(fontsize=9)
  
plt.tight_layout()
plt.savefig('q2.png',dpi=300)