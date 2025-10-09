# plot_results_from_per_client.py
import os
import pandas as pd
import matplotlib.pyplot as plt

PER_CLIENT_DIR = os.path.join("analysis", "per_client")
PLOTS_DIR = "plots"
os.makedirs(PLOTS_DIR, exist_ok=True)

SCENARIOS = [1,2,3,4,5]

throughput_vals = []
delay_vals = []
loss_vals = []
scenario_labels = []

for s in SCENARIOS:
    fname = os.path.join(PER_CLIENT_DIR, f"scenario{s}_metrics.csv")
    if not os.path.isfile(fname):
        print(f"[!] Missing per-client CSV for scenario{s}: {fname} - skipping")
        continue
    df = pd.read_csv(fname)
    # Normalize numeric columns (handle empty strings)
    df['throughput_bps'] = pd.to_numeric(df.get('throughput_bps', pd.Series()), errors='coerce')
    df['delay_s'] = pd.to_numeric(df.get('delay_s', pd.Series()), errors='coerce')
    df['loss_pct'] = pd.to_numeric(df.get('loss_pct', pd.Series()), errors='coerce')

    # compute averages (safely)
    thr_mean = df['throughput_bps'].dropna().mean() if not df['throughput_bps'].dropna().empty else 0.0
    delay_mean = df['delay_s'].dropna().mean() if not df['delay_s'].dropna().empty else 0.0
    loss_mean = df['loss_pct'].dropna().mean() if not df['loss_pct'].dropna().empty else 0.0

    throughput_vals.append(thr_mean / 1e6)  # to Mbps
    delay_vals.append(delay_mean * 1000)    # to ms
    loss_vals.append(loss_mean)
    scenario_labels.append(f"Scenario {s}")

# Plotting
if throughput_vals:
    plt.figure(figsize=(8,5))
    plt.bar(scenario_labels, throughput_vals, color='steelblue')
    plt.ylabel("Average Throughput (Mbps)")
    plt.title("Per-Client Average Throughput Across Scenarios")
    plt.grid(axis='y', linestyle='--', alpha=0.5)
    plt.tight_layout()
    plt.savefig(os.path.join(PLOTS_DIR, "throughput.png"), dpi=300)
    plt.close()

if delay_vals:
    plt.figure(figsize=(8,5))
    plt.bar(scenario_labels, delay_vals, color='darkorange')
    plt.ylabel("Average End-to-End Delay (ms)")
    plt.title("Per-Client Average End-to-End Delay Across Scenarios")
    plt.grid(axis='y', linestyle='--', alpha=0.5)
    plt.tight_layout()
    plt.savefig(os.path.join(PLOTS_DIR, "delay.png"), dpi=300)
    plt.close()

if loss_vals:
    plt.figure(figsize=(8,5))
    plt.bar(scenario_labels, loss_vals, color='firebrick')
    plt.ylabel("Packet Loss (%)")
    plt.title("Average Packet Loss Across Scenarios")
    plt.grid(axis='y', linestyle='--', alpha=0.5)
    plt.tight_layout()
    plt.savefig(os.path.join(PLOTS_DIR, "packet_loss.png"), dpi=300)
    plt.close()

print("Plots saved in 'plots/' directory:")
for f in os.listdir(PLOTS_DIR):
    print(" -", f)