import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import odeint

# ============================================================================
# PHARMACOKINETIC MODEL FOR ALUMINUM IN PRETERM INFANT
# Edge Case: 1.5% Burst Release, Severe Prematurity
# ============================================================================

class PretermAluminumPK:
    def __init__(self):
        # PATIENT PARAMETERS
        self.weight_kg = 1.2
        self.blood_volume_L = 0.085 * self.weight_kg  # 85 mL/kg = 0.102 L
        
        # TRANSFERRIN PARAMETERS
        self.transferrin_conc_mg_dL = 100  # Severe prematurity
        self.transferrin_total_mg = self.transferrin_conc_mg_dL * (self.blood_volume_L * 10)  # Convert L to dL
        self.transferrin_MW = 80000  # g/mol
        self.transferrin_moles = self.transferrin_total_mg / 1000 / self.transferrin_MW
        
        # BINDING CAPACITY
        self.binding_sites_per_transferrin = 2
        self.iron_saturation = 0.50
        self.available_sites = self.transferrin_moles * self.binding_sites_per_transferrin * (1 - self.iron_saturation)
        
        # Aluminum molecular weight
        self.al_MW = 27  # g/mol
        self.max_al_binding_mg = self.available_sites * self.al_MW * 1000  # Convert to mg
        self.max_al_binding_ug = self.max_al_binding_mg * 1000  # Convert to μg
        
        # RENAL CLEARANCE
        # Normal infant GFR ~30 mL/min/1.73m², BSA for 1.2kg ≈ 0.05 m²
        # Preterm: 30% of normal
        self.GFR_mL_min = 30 * 0.3 * (0.05 / 1.73)  # = 0.26 mL/min
        self.renal_clearance_L_hr = self.GFR_mL_min * 60 / 1000 * 0.8  # 80% of GFR for Al clearance
        
        # VACCINE PARAMETERS
        self.total_al_dose_ug = 250  # μg
        self.burst_fraction = 0.015  # 1.5%
        self.burst_release_ug = self.total_al_dose_ug * self.burst_fraction
        self.release_duration_hr = 24
        
        # DISTRIBUTION
        self.volume_distribution_L = self.blood_volume_L * 3  # Extracellular fluid
        
    def release_rate(self, t):
        """Aluminum release from injection site (μg/hr)"""
        if t <= self.release_duration_hr:
            return self.burst_release_ug / self.release_duration_hr
        else:
            return 0
    
    def pk_model(self, state, t):
        """
        Two-compartment model:
        state[0] = Al at injection site (μg)
        state[1] = Al in plasma (free + bound) (μg)
        state[2] = Al eliminated (cumulative) (μg)
        """
        al_depot = state[0]
        al_plasma = state[1]
        
        # Release from depot
        k_release = self.release_rate(t)
        
        # Renal elimination (first-order)
        plasma_conc_ug_L = al_plasma / self.volume_distribution_L
        elimination_rate = plasma_conc_ug_L * self.renal_clearance_L_hr
        
        # Differential equations
        d_depot = -k_release
        d_plasma = k_release - elimination_rate
        d_eliminated = elimination_rate
        
        return [d_depot, d_plasma, d_eliminated]
    
    def calculate_free_aluminum(self, total_plasma_ug):
        """Calculate free (unbound) aluminum given total plasma load"""
        total_al_moles = (total_plasma_ug / 1000) / self.al_MW
        
        if total_al_moles <= self.available_sites:
            # All aluminum is bound
            bound_fraction = 1.0
            free_al_ug = 0
        else:
            # Saturation exceeded
            bound_al_moles = self.available_sites
            free_al_moles = total_al_moles - bound_al_moles
            free_al_ug = free_al_moles * self.al_MW * 1000
            bound_fraction = bound_al_moles / total_al_moles
        
        return free_al_ug, bound_fraction
    
    def run_simulation(self, duration_hr=72):
        """Run PK simulation"""
        # Initial conditions
        initial_state = [
            self.burst_release_ug,  # All burst dose starts in depot
            0,  # No plasma aluminum initially
            0   # Nothing eliminated yet
        ]
        
        # Time points
        t = np.linspace(0, duration_hr, 1000)
        
        # Solve ODE
        solution = odeint(self.pk_model, initial_state, t)
        
        # Extract results
        al_depot = solution[:, 0]
        al_plasma = solution[:, 1]
        al_eliminated = solution[:, 2]
        
        # Calculate free aluminum at each timepoint
        free_al = np.zeros_like(al_plasma)
        bound_fraction = np.zeros_like(al_plasma)
        
        for i, plasma_load in enumerate(al_plasma):
            free_al[i], bound_fraction[i] = self.calculate_free_aluminum(plasma_load)
        
        return t, al_depot, al_plasma, al_eliminated, free_al, bound_fraction

# ============================================================================
# RUN SIMULATION
# ============================================================================

model = PretermAluminumPK()

print("=" * 70)
print("PRETERM INFANT ALUMINUM PHARMACOKINETIC SIMULATION")
print("Edge Case: 1.5% Burst Release, Severe Prematurity")
print("=" * 70)
print(f"\nPATIENT PARAMETERS:")
print(f"  Weight: {model.weight_kg} kg")
print(f"  Blood volume: {model.blood_volume_L * 1000:.1f} mL")
print(f"  GFR: {model.GFR_mL_min:.2f} mL/min (30% of normal)")
print(f"  Transferrin: {model.transferrin_conc_mg_dL} mg/dL")
print(f"  Iron saturation: {model.iron_saturation * 100:.0f}%")

print(f"\nTRANSFERRIN BINDING CAPACITY:")
print(f"  Total transferrin: {model.transferrin_total_mg:.2f} mg")
print(f"  Available binding sites: {model.available_sites * 1e6:.2f} × 10⁻⁶ mol")
print(f"  Maximum Al binding capacity: {model.max_al_binding_ug:.2f} μg")

print(f"\nVACCINE EXPOSURE:")
print(f"  Total aluminum dose: {model.total_al_dose_ug} μg")
print(f"  Burst release fraction: {model.burst_fraction * 100}%")
print(f"  Burst release amount: {model.burst_release_ug:.2f} μg")
print(f"  Release duration: {model.release_duration_hr} hours")

print(f"\nCLEARANCE:")
print(f"  Renal clearance: {model.renal_clearance_L_hr * 1000:.2f} mL/hr")

# Run simulation
t, depot, plasma, eliminated, free_al, bound_frac = model.run_simulation(72)

# Find peak values
peak_plasma_idx = np.argmax(plasma)
peak_plasma_time = t[peak_plasma_idx]
peak_plasma_load = plasma[peak_plasma_idx]
peak_free_al = free_al[peak_plasma_idx]
peak_bound_frac = bound_frac[peak_plasma_idx]

print(f"\n" + "=" * 70)
print("SIMULATION RESULTS:")
print("=" * 70)
print(f"\nPEAK PLASMA ALUMINUM:")
print(f"  Time to peak: {peak_plasma_time:.1f} hours")
print(f"  Total plasma load: {peak_plasma_load:.2f} μg")
print(f"  Transferrin-bound fraction: {peak_bound_frac * 100:.1f}%")
print(f"  FREE (unbound) aluminum: {peak_free_al:.3f} μg")

# Calculate saturation ratio
saturation_ratio = peak_plasma_load / model.max_al_binding_ug
print(f"\nTRANSFERRIN SATURATION:")
print(f"  Binding capacity: {model.max_al_binding_ug:.2f} μg")
print(f"  Peak load: {peak_plasma_load:.2f} μg")
print(f"  Saturation ratio: {saturation_ratio:.2f} ({saturation_ratio * 100:.0f}%)")

if saturation_ratio > 1.0:
    print(f"  ⚠️  BUFFER EXCEEDED by {(saturation_ratio - 1) * 100:.1f}%")
else:
    print(f"  ✓ Buffer holds (safety margin: {(1 - saturation_ratio) * 100:.1f}%)")

# Plasma concentration for comparison to toxicity thresholds
peak_plasma_conc_ug_L = peak_plasma_load / model.volume_distribution_L
print(f"\nPLASMA CONCENTRATION:")
print(f"  Peak concentration: {peak_plasma_conc_ug_L:.1f} μg/L")
print(f"  (Baseline Al in healthy infants: ~5-10 μg/L)")

# Calculate AUC (area under curve) for cumulative exposure
from scipy.integrate import trapz
auc_plasma = trapz(plasma, t)
print(f"\nCUMULATIVE EXPOSURE (AUC₀₋₇₂):")
print(f"  {auc_plasma:.1f} μg·hr")

print("\n" + "=" * 70)

# Save data for plotting
np.savez('pk_simulation_results.npz', 
         t=t, depot=depot, plasma=plasma, eliminated=eliminated,
         free_al=free_al, bound_frac=bound_frac,
         max_binding=model.max_al_binding_ug)

print("Data saved to pk_simulation_results.npz")

# Calculate AUC manually
auc_plasma = np.trapz(plasma, t)
print(f"\nCUMULATIVE EXPOSURE (AUC₀₋₇₂):")
print(f"  {auc_plasma:.1f} μg·hr")

print("\n" + "=" * 70)

# Save data
np.savez('pk_simulation_results.npz', 
         t=t, depot=depot, plasma=plasma, eliminated=eliminated,
         free_al=free_al, bound_frac=bound_frac,
         max_binding=model.max_al_binding_ug)

print("Data saved for visualization")
