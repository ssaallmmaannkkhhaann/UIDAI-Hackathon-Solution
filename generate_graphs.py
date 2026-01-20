import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# ==========================================
# GRAPH 1: The "Service Desert" Proof
# ==========================================
# Mock Data based on your Pashchimi Singhbhum analysis
data = {
    'Location Type': ['Urban Hub (833201)', 'Rural Cluster (833222)', 'Rural Cluster (833220)', 'Rural Cluster (835102)'],
    'Transactions': [19647, 1, 1, 2],
    'Population Density': ['High', 'High', 'High', 'High'],
    'Status': ['Saturated', 'Service Desert', 'Service Desert', 'Service Desert']
}
df_inequality = pd.DataFrame(data)

plt.figure(figsize=(10, 6))
# Create colors: Red for Saturated, Blue for Desert
colors = ['#ff4d4d' if s == 'Saturated' else '#3399ff' for s in df_inequality['Status']]

bars = plt.bar(df_inequality['Location Type'], df_inequality['Transactions'], color=colors)

# Add value labels
for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2., height,
             f'{height:,}', ha='center', va='bottom', fontsize=12, fontweight='bold')

plt.title('The "Hidden" Inequality: Why District Averages Fail', fontsize=14, fontweight='bold')
plt.ylabel('Annual Transactions', fontsize=12)
plt.xlabel('Pincode Location', fontsize=12)
plt.grid(axis='y', linestyle='--', alpha=0.3)

# Add annotation
plt.annotate('Static Center Here\n(Overcrowded)', xy=(0, 19000), xytext=(0.8, 15000),
             arrowprops=dict(facecolor='black', shrink=0.05))
plt.annotate('No Center Here\n(Exclusion)', xy=(1, 50), xytext=(1.5, 5000),
             arrowprops=dict(facecolor='black', shrink=0.05))

plt.tight_layout()
plt.savefig('inequality_graph.png', dpi=300)
print("✅ Graph 1 Saved: inequality_graph.png")


# ==========================================
# GRAPH 2: The "Cluster Routing" Solution
# ==========================================
# Visualizing how we group Pincodes into a "Route"
# We simulate XY coordinates for Pincodes
np.random.seed(42)
pincodes_x = [10, 12, 11, 40, 42, 41] # Two clusters
pincodes_y = [10, 11, 12, 40, 41, 42]
labels = ['833222', '833220', '833221', '833101', '833102', '833103']
cluster_id = ['Route A', 'Route A', 'Route A', 'Route B', 'Route B', 'Route B']

plt.figure(figsize=(8, 8))
sns.scatterplot(x=pincodes_x, y=pincodes_y, hue=cluster_id, style=cluster_id, s=200, palette='viridis')

# Draw lines for routes
plt.plot([10, 12, 11, 10], [10, 11, 12, 10], 'b--', alpha=0.5, label='Projected Van Path (Route A)')
plt.plot([40, 42, 41, 40], [40, 41, 42, 40], 'g--', alpha=0.5, label='Projected Van Path (Route B)')

for i, txt in enumerate(labels):
    plt.annotate(txt, (pincodes_x[i]+0.5, pincodes_y[i]), fontsize=10)

plt.title('Micro-Routing Algorithm: Clustering Service Deserts', fontsize=14, fontweight='bold')
plt.xlabel('Longitude (Simulated)', fontsize=12)
plt.ylabel('Latitude (Simulated)', fontsize=12)
plt.legend(loc='upper left')
plt.grid(True, linestyle=':', alpha=0.6)

plt.tight_layout()
plt.savefig('route_cluster_graph.png', dpi=300)
print("✅ Graph 2 Saved: route_cluster_graph.png")