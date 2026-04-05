import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

# himpunan fuzzy
barang_terjual = ctrl.Antecedent(np.arange(0, 101, 1), 'barang_terjual')
permintaan = ctrl.Antecedent(np.arange(0, 301, 1), 'permintaan')
harga_per_item = ctrl.Antecedent(np.arange(0, 100001, 1), 'harga_per_item')
profit = ctrl.Antecedent(np.arange(0, 4000001, 1), 'profit')
stok_makanan = ctrl.Consequent(np.arange(0, 1001, 1), 'stok_makanan')

# barang terjual
barang_terjual['sedikit'] = fuzz.trimf(barang_terjual.universe, [0, 0, 40])
barang_terjual['sedang'] = fuzz.trimf(barang_terjual.universe, [30, 50, 70])
barang_terjual['banyak'] = fuzz.trimf(barang_terjual.universe, [60, 100, 100])

# permintaan
permintaan['sedikit'] = fuzz.trimf(permintaan.universe, [0, 0, 100])
permintaan['sedang'] = fuzz.trimf(permintaan.universe, [50, 150, 250])
permintaan['tinggi'] = fuzz.trimf(permintaan.universe, [200, 300, 300])

# harga per item
harga_per_item['murah'] = fuzz.trimf(harga_per_item.universe, [0, 0, 40000])
harga_per_item['sedang'] = fuzz.trimf(harga_per_item.universe, [30000, 50000, 80000])
harga_per_item['mahal'] = fuzz.trimf(harga_per_item.universe, [60000, 100000, 100000])

# profit
profit['rendah'] = fuzz.trimf(profit.universe, [0, 0, 1000000])
profit['sedang'] = fuzz.trimf(profit.universe, [1000000, 2000000, 2500000])
profit['tinggi'] = fuzz.trapmf(profit.universe, [1500000, 2500000, 4000000, 4000000])

# stok makanan
stok_makanan['sedang'] = fuzz.trimf(stok_makanan.universe, [100, 500, 900])
stok_makanan['banyak'] = fuzz.trapmf(stok_makanan.universe, [600, 1000, 1000, 1000])

# aturan
rule1 = ctrl.Rule(barang_terjual['banyak'] & permintaan['tinggi'] & harga_per_item['murah'] & profit['tinggi'], stok_makanan['banyak'])
rule2 = ctrl.Rule(barang_terjual['banyak'] & permintaan['tinggi'] & harga_per_item['murah'] & profit['sedang'], stok_makanan['sedang'])
rule3 = ctrl.Rule(barang_terjual['banyak'] & permintaan['sedang'] & harga_per_item['murah'] & profit['sedang'], stok_makanan['sedang'])
rule4 = ctrl.Rule(barang_terjual['sedang'] & permintaan['tinggi'] & harga_per_item['murah'] & profit['sedang'], stok_makanan['sedang'])
rule5 = ctrl.Rule(barang_terjual['sedang'] & permintaan['tinggi'] & harga_per_item['murah'] & profit['tinggi'], stok_makanan['banyak'])
rule6 = ctrl.Rule(barang_terjual['sedikit'] & permintaan['sedikit'] & harga_per_item['sedang'] & profit['sedang'], stok_makanan['sedang'])

# interface engine & system
engine  = ctrl.ControlSystem([rule1, rule2, rule3, rule4, rule5, rule6])
system = ctrl.ControlSystemSimulation(engine)

system.input['barang_terjual'] = 80
system.input['permintaan'] = 255
system.input['harga_per_item'] = 25000
system.input['profit'] = 3500000

system.compute()
print(f"Stok Makanan: {system.output['stok_makanan']:.2f}")
stok_makanan.view(sim=system)
input("Press Enter...")