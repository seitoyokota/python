import matplotlib.pyplot as plt

# ==============================================================================
# OUTPOST ASO-4 CORRUPTED TELEMETRY DUMP (v3)
# WARNING: Do not modify the raw lists or the six unlabeled streams below.
# Use the ASO-4 Companion Sensor Guide to figure out what each stream represents.
# ==============================================================================

raw_1 = [
    34, 33, 32, 34, 38, 42, 46, 49, 50, 48, 45, 41,
    38, 35, 33, 32, 33, 36, 40, 45, 48, 49, 14, 14,
    14, 14, 14, 44, 41, 38, 35, 33, 32, 33, 36, 40
]

raw_2a = [
    120, 121, 119, 120, 122, 118, 120, 121, 119, 120, 120, 122,
    119, 121, 120, 118, 120, 121, 119, 120, 122, 118, 120, 121
]

raw_2b = [
    20, 25, 27, 32, 38, 38, 44, 49, 51, 56, 20, 30,
    35, 45, 52, 58, 68, 21, 31, 44, 58, 66, 80, 93
]

raw_3 = [
    1013.0, 1012.9, 1012.7, 1012.4, 1011.8, 1010.8, 1009.3, 1007.3,
    1004.8, 1001.8, 998.8, 996.3, 994.8, 994.8, 996.3, 998.8,
    1001.8, 1004.8, 1007.3, 1009.3, 1010.8, 1011.8, 1012.4, 1012.7,
    1012.9
]

raw_4 = [
    (846.4, 800.0, 48), (330.3, 769.7, 58), (300.0, 946.4, 9),
    (500.0, 200.0, 47), (415.1, 684.9, 79), (900.0, 600.0, 52),
    (652.0, 752.0, 7), (100.0, 600.0, 49), (245.4, 854.6, 35),
    (500.0, 1000.0, 50), (153.6, 800.0, 11), (457.6, 642.4, 92),
    (846.4, 400.0, 50), (596.4, 485.1, 14), (153.6, 400.0, 53),
    (287.9, 812.1, 42), (700.0, 946.4, 55), (280.8, 380.8, 6),
    (700.0, 253.6, 54), (372.7, 727.3, 67), (300.0, 253.6, 51)
]

raw_5 = [
    34, 76, 18, 32, 75, 35, 30, 77, 36, 20,
    74, 33, 37, 15, 78, 31, 34, 76, 35, 28,
    36, 72, 33, 19, 77, 38, 75, 32, 35, 80,
    74, 31, 16, 79, 34, 76, 37, 17, 73, 33
]

# --- UNLABELED TELEMETRY STREAMS ---

stream_alpha = [round((v - 32) * 5 / 9, 2) for v in raw_1]

stream_beta = [a - b for a, b in zip(raw_2a, raw_2b)]

stream_gamma = [round(raw_3[i] - raw_3[i - 1], 2) for i in range(1, len(raw_3))]

stream_delta = [round(a - 500, 1) for a, b, c in raw_4 if c >= 15]

stream_epsilon = [round(b - 600, 1) for a, b, c in raw_4 if c >= 15]

stream_zeta = [v - 20 for v in raw_5 if v > 20]

# ==============================================================================
# WRITE YOUR PART 3 PLOTTING CODE BELOW THIS LINE
# ==============================================================================

fig, axes = plt.subplots(2, 3, figsize=(12, 7))
axes = axes.flatten()

axes[0].plot(stream_alpha)
axes[0].set_title("Figure 1: Outside Air Temperature")
axes[0].set_xlabel("Time (hours)")
axes[0].set_ylabel("Outside Air Temperature (C)")

axes[1].plot(stream_beta)
axes[1].axhline(y=45,linestyle='--',label='Blackout Threshold (45)')
axes[1].set_title("Figure 2: Remaining Battery")
axes[1].set_xlabel("Time (ticks)")
axes[1].set_ylabel("Remaining Battery (power units)")
axes[1].legend()

axes[2].plot(stream_gamma)
axes[2].axhline(y=0,label='y = 0 (Storm Eye)')
axes[2].set_title("Figure 3: Hourly Pressure Change")
axes[2].set_xlabel("Time (intervals)")
axes[2].set_ylabel("Pressure change (mb/hr)")
axes[2].legend()
print("Mean pressure change: ", sum(stream_gamma) / len(stream_gamma))

axes[3].scatter(stream_delta,stream_epsilon)
axes[3].set_title("Figure 4: Perimeter Motion Grid")
axes[3].set_xlabel("East–West (m)")
axes[3].set_ylabel("North–South (m)")
axes[3].axis('equal')
axes[3].grid(True, alpha=0.3)
axes[3].plot(0, 0, marker='*', markersize=18, color='crimson', label='Main Observation Tower')
axes[3].legend()

axes[4].hist(stream_zeta,bins=15)
axes[4].axvline(x=sum(stream_zeta)/len(stream_zeta),label=f'Mean = {sum(stream_zeta)/len(stream_zeta):.1f}')
axes[4].set_title("Figure 5: Clean Signal Strength")
axes[4].set_xlabel("Clean Signal Strength (signal pts)")
axes[4].set_ylabel("Frequency")
axes[4].legend()
print("Mean clean signal:", sum(stream_zeta)/len(stream_zeta))

axes[5].axis('off')
plt.tight_layout()
plt.show()
