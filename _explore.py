import pandas as pd

df = pd.read_csv('fleet_history.csv')
broke = df[df['broke_down'] == 1]
ok    = df[df['broke_down'] == 0]

print('=== km_since_service percentiles ===')
for q in [25, 50, 75, 90]:
    pb = broke['km_since_service'].quantile(q/100)
    po = ok['km_since_service'].quantile(q/100)
    print(f'  p{q}: broke={pb:.0f}  ok={po:.0f}')

threshold = 10000
b_above = (broke['km_since_service'] > threshold).sum()
o_above = (ok['km_since_service'] > threshold).sum()
print(f'\nkm_since_service > {threshold}: broke {b_above}/{len(broke)} ({b_above/len(broke)*100:.0f}%)   ok {o_above}/{len(ok)} ({o_above/len(ok)*100:.0f}%)')

print('\n=== load_factor percentiles ===')
for q in [25, 50, 75, 90]:
    pb = broke['load_factor'].quantile(q/100)
    po = ok['load_factor'].quantile(q/100)
    print(f'  p{q}: broke={pb:.2f}  ok={po:.2f}')

lf_threshold = 0.6
b_hi = (broke['load_factor'] >= lf_threshold).sum()
o_hi = (ok['load_factor'] >= lf_threshold).sum()
print(f'\nload_factor >= {lf_threshold}: broke {b_hi}/{len(broke)} ({b_hi/len(broke)*100:.0f}%)   ok {o_hi}/{len(ok)} ({o_hi/len(ok)*100:.0f}%)')

print('\n=== avg_daily_km percentiles ===')
for q in [25, 50, 75, 90]:
    pb = broke['avg_daily_km'].quantile(q/100)
    po = ok['avg_daily_km'].quantile(q/100)
    print(f'  p{q}: broke={pb:.0f}  ok={po:.0f}')

print('\n=== Confirm odometer and age are non-predictors ===')
od_b = broke['odometer_km'].mean()
od_o = ok['odometer_km'].mean()
ag_b = broke['age_years'].mean()
ag_o = ok['age_years'].mean()
print(f'odometer mean: broke={od_b:.0f}  ok={od_o:.0f}  diff={abs(od_b-od_o):.0f} km')
print(f'age mean:      broke={ag_b:.2f}  ok={ag_o:.2f}  diff={abs(ag_b-ag_o):.2f} yr')
