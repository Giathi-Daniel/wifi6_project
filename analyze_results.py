import os
import re
import matplotlib.pyplot as plt
import pandas as pd

# -------------------------------
# CONFIGURATION
# -------------------------------
RESULTS_DIR = "results"
PLOTS_DIR = "plots"

# Create plots directory if not exists
os.makedirs(PLOTS_DIR, exist_ok=True)

# Scenario labels for readability
SCENARIOS = {
    "scenario1": "Scenario 1: 90 Wired, 0 Wireless",
    "scenario2": "Scenario 2: 70 Wired, 20 Wireless",
    "scenario3": "Scenario 3: 50 Wired, 40 Wireless",
    "scenario4": "Scenario 4: 30 Wired, 60 Wireless",
    "scenario5": "Scenario 5: 0 Wired, 90 Wireless"
}

# Metrics to analyze
METRICS = {
    "throughput": "app[0].endToEndDelay:mean",   # Example metric name (may vary)
    "delay": "app[0].endToEndDelay:mean",
    "jitter": "app[0].jitter:mean",
    "packetLoss": "app[0].packetLossRate:mean"
}

# -------------------------------
# Helper function to parse scalar files
# -------------------------------
def parse_scalar_file(filepath):
    data = {}
    with open(filepath, "r", encoding="utf-8") as f:
        for line in f:
            # Typical scalar line: scalar <module> <name> <value>
            if line.startswith("scalar"):
                parts = line.strip().split()
                if len(parts) >= 4:
                    name = parts[2]
                    value = parts[3]
                    try:
                        data[name] = float(value)
                    except ValueError:
                        continue
    return data

# -------------------------------
# Collect metrics for all scenarios
# -------------------------------
results = []

for filename in os.listdir(RESULTS_DIR):
    if filename.endswith(".sca"):
        scenario_name = filename.split("_")[0]  # scenario1, scenario2...
        scenario_label = SCENARIOS.get(scenario_name, scenario_name)
        filepath = os.path.join(RESULTS_DIR, filename)

        scalar_data = parse_scalar_file(filepath)
        scenario_results = {
            "Scenario": scenario_label,
            "Throughput (Mbps)": scalar_data.get("throughput:mean", 0) * 8 / 1e6,  # bits/sec → Mbps
            "Delay (s)": scalar_data.get("endToEndDelay:mean", 0),
            "Jitter (s)": scalar_data.get("jitter:mean", 0),
            "Packet Loss (%)": scalar_data.get("packetLossRate:mean", 0) * 100
        }

        results.append(scenario_results)

# Convert to DataFrame
df = pd.DataFrame(results)
df = df.sort_values("Scenario")
print("\n📊 Simulation Results Summary:\n")
print(df.to_string(index=False))

# -------------------------------
# Plot graphs
# -------------------------------

def plot_metric(metric, ylabel):
    plt.figure(figsize=(8, 5))
    plt.bar(df["Scenario"], df[metric], color="teal")
    plt.xticks(rotation=20, ha="right")
    plt.ylabel(ylabel)
    plt.title(f"{metric} Comparison Across Scenarios")
    plt.tight_layout()
    plt.grid(axis="y", linestyle="--", alpha=0.6)
    filename = os.path.join(PLOTS_DIR, f"{metric.lower().replace(' ', '_')}.png")
    plt.savefig(filename)
    plt.close()
    print(f"✅ Saved plot: {filename}")

# Plot all 4 metrics
plot_metric("Throughput (Mbps)", "Throughput (Mbps)")
plot_metric("Delay (s)", "Average Delay (s)")
plot_metric("Jitter (s)", "Average Jitter (s)")
plot_metric("Packet Loss (%)", "Packet Loss (%)")

print("\n✅ All plots saved in the 'plots/' folder.")