# Queries cost megabytes and seconds; blurring costs power

<div class="grid grid-cols-3 gap-8" style="margin-top: 10px">
<div v-click>
<BarChart title="MB per query" xlabel="drones in city"
  :categories="['100', '200', '500', '1k', '2k', '10k']"
  :values="[0.69, 1.34, 3.31, 6.59, 13.14, 65.6]"
  :labels="['0.7', '1.3', '3.3', '6.6', '13', '66']"
  :max="70" :highlight="3" />
</div>
<div v-click>
<BarChart title="Seconds per query (4G)" xlabel="drones in city"
  :categories="['100', '200', '500', '1k', '2k', '10k']"
  :values="[4.52, 8.84, 13.36, 16.33, 23.82, 65.89]"
  :errors="[1.29, 1.59, 1.96, 4.09, 4.06, 29.02]"
  :labels="['4.5', '8.8', '13', '16', '24', '66']"
  :max="100" :highlight="3" />
</div>
<div v-click>
<BarChart title="PD-ROS cost" xlabel="vs. no redirection"
  :categories="['time', 'CPU\nuse', 'CPU+GPU\npower']"
  :values="[0.26, 70.34, 101.8]"
  :labels="['+0.3%', '+70%', '+102%']"
  :max="120" :highlight="2" />
</div>
</div>

<Cite>Figs. 3–4 (pp. 36–37): phone emulated by NVIDIA Xavier NX; 4G to Azure US East; mean ± s.d. Fig. 6c (p. 39): 250 frames, 320×240, Xavier NX.</Cite>

<!--
- n = 1000: 6.59 MB, 16.33 ± 4.09 s
- linear in n
- ≈ 76 mAh/h at 1 query / 5 min
- phone = Xavier NX, no MPC on Android
- LAN: 78.66 ms at n = 1000
- click: PD-ROS, time +0.26%
- CPU 18.7% → 31.8%
- CPU+GPU rail ×2 (paper +101.8%, recomputed +101.9%)
- field test: 19/20 correct (p. 37)
-->
