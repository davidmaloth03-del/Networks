import numpy as np
import matplotlib.pyplot as plt

# Define the materials and their properties
materials = {
    'Cu': {'εr': 1, 'σ': 5.8e7},
    'Doped Si': {'εr': 11.8, 'σ': 1e3},
    'Sea water': {'εr': 81, 'σ': 4},
    'Earth (Moist)': {'εr': 10, 'σ': 1},
    'Earth (Dry)': {'εr': 4, 'σ': 1e-4},
    'Marble': {'εr': 8, 'σ': 1e-5},
    'Wood': {'εr': 2.5, 'σ': 3.3e-9},
    'Mica': {'εr': 6, 'σ': 1e-15}
}

# Constants
ε0 = 8.854e-12  # Permittivity of free space

# Generate frequency range
f = np.logspace(1, 18, 18)  # 10 Hz to 10^18 Hz, 18 points

# Create the plot
plt.figure(figsize=(12, 8))

# Plot for each material
for material, properties in materials.items():
    εr = properties['εr']
    σ = properties['σ']
    
    # Calculate Loss-tangent
    loss_tangent = σ / (2 * np.pi * f * ε0 * εr)
    
    # Plot
    plt.loglog(f, loss_tangent, label=material, marker='o')

# Set labels and title
plt.xlabel('Frequency (Hz)')
plt.ylabel('Loss-tangent (σ/ωε)')
plt.title('Loss-tangent vs Frequency for Various Materials')

# Add legend
plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')

# Add grid
plt.grid(True, which="both", ls="-", alpha=0.2)

# Adjust layout and display
plt.tight_layout()
plt.show()