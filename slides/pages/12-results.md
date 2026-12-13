---
section: 'Results & Limits'
---

# Queries scale with drones; blurring adds CPU and power

<div class="grid grid-cols-3 gap-8" style="margin-top: 22px">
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
<BarChart title="Extra cost on the drone" xlabel="vs. raw feed"
  :categories="['time', 'CPU\nuse', 'system\npower', 'CPU+\nGPU\npower']"
  :values="[0.26, 70.34, 20.34, 101.9]"
  :labels="['+0.3%', '+70%', '+20%', '+102%']"
  :max="125" :highlight="2" />
</div>
</div>

<Cite>Figs. 3–4 (pp. 36–37): phone emulated by NVIDIA Xavier NX; 4G to Azure US East; mean ± s.d.<br>Fig. 6c (p. 39): Xavier NX, 250 frames, 320×240; baseline: the app reads the raw feed.</Cite>

<!--
- click: linear in n; n = 1000 → 6.59 MB
- ≈ 76 mAh/h at 1 query / 5 min
- click: 4G 16.33 ± 4.09 s; LAN 78.66 ms
- Xavier NX emulates phone: no Android MPC, authors say
- field test: 19/20, fixed camera, no flight (p. 37)
- click: PD-ROS time +0.26%, system 5V rail +20.3%
- CPU 18.7 → 31.8% (+70%); CPU+GPU +101.9%
- cam2image launch: 4.78 s → 10.66 s (+123%, p. 40)
-->
