# ==========================================================
# NOISE-AWARE QUANTUM INTERNET
# QAOA BASED QUANTUM NETWORK ROUTING
# ==========================================================

!pip install qiskit qiskit-aer scipy matplotlib -q

import numpy as np
import matplotlib.pyplot as plt

from scipy.optimize import minimize
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram

# ==========================================================
# STEP 1: DEFINE NETWORK ROUTES
# ==========================================================

routes = {
    '00': {
        'path': 'A -> B -> D -> F',
        'cost': 12
    },

    '01': {
        'path': 'A -> C -> D -> F',
        'cost': 8
    },

    '10': {
        'path': 'A -> C -> E -> F',
        'cost': 9
    },

    '11': {
        'path': 'Invalid Route',
        'cost': 100
    }
}

print("QUANTUM NETWORK ROUTES")

for state, data in routes.items():
    print(state, data)


# ==========================================================
# STEP 2: DEFINE QUBO COST FUNCTION
# ==========================================================

def calculate_cost(bitstring):

    x0 = int(bitstring[0])
    x1 = int(bitstring[1])

    cost = 12 - 4*x0 - 3*x1 + 95*x0*x1

    return cost


print("\nQUBO COST FUNCTION:")
print("C(x0,x1) = 12 - 4x0 - 3x1 + 95x0x1")


# ==========================================================
# STEP 3: CREATE QAOA CIRCUIT
# ==========================================================

def create_qaoa_circuit(gamma, beta):

    qc = QuantumCircuit(2)

    # Initial superposition
    qc.h(0)
    qc.h(1)

    # Cost Hamiltonian evolution
    qc.rz(-43.5 * gamma, 0)
    qc.rz(-44.5 * gamma, 1)

    # Interaction term
    qc.cx(0, 1)
    qc.rz(47.5 * gamma, 1)
    qc.cx(0, 1)

    # Mixer Hamiltonian
    qc.rx(2 * beta, 0)
    qc.rx(2 * beta, 1)

    return qc


# ==========================================================
# STEP 4: INITIALIZE QUANTUM SIMULATOR
# ==========================================================

simulator = AerSimulator()

SHOTS = 4096


# ==========================================================
# STEP 5: DEFINE OBJECTIVE FUNCTION
# ==========================================================

def objective(params):

    gamma, beta = params

    qc = create_qaoa_circuit(gamma, beta)

    qc.measure_all()

    compiled = transpile(
        qc,
        simulator,
        seed_transpiler=42
    )

    result = simulator.run(
        compiled,
        shots=SHOTS,
        seed_simulator=42
    ).result()

    counts = result.get_counts()

    total_cost = 0

    for bitstring, count in counts.items():

        # Correct Qiskit measurement bit ordering
        logical_bits = bitstring[::-1]

        cost = calculate_cost(logical_bits)

        total_cost += cost * count

    expected_cost = total_cost / SHOTS

    return expected_cost


# ==========================================================
# STEP 6: OPTIMIZE QAOA PARAMETERS
# ==========================================================

initial_parameters = [0.5, 0.5]

optimization = minimize(
    objective,
    initial_parameters,
    method='COBYLA',
    options={
        'maxiter': 150,
        'rhobeg': 0.5
    }
)

gamma, beta = optimization.x

print("\nOPTIMIZED QAOA PARAMETERS")

print("Gamma:", gamma)
print("Beta:", beta)

print("Minimum Expected Cost:", optimization.fun)


# ==========================================================
# STEP 7: GENERATE FINAL QAOA CIRCUIT
# ==========================================================

final_circuit = create_qaoa_circuit(
    gamma,
    beta
)

final_circuit.measure_all()

print("\nFINAL QAOA CIRCUIT")

print(final_circuit.draw())


# ==========================================================
# STEP 8: RUN FINAL QUANTUM SIMULATION
# ==========================================================

compiled_circuit = transpile(
    final_circuit,
    simulator,
    seed_transpiler=42
)

final_result = simulator.run(
    compiled_circuit,
    shots=SHOTS,
    seed_simulator=123
).result()

counts = final_result.get_counts()

print("\nFINAL QAOA MEASUREMENT RESULTS")

print(counts)


# ==========================================================
# STEP 9: CALCULATE ROUTE PROBABILITIES
# ==========================================================

logical_counts = {}

for bitstring, count in counts.items():

    logical_bits = bitstring[::-1]

    logical_counts[logical_bits] = count


print("\nLOGICAL ROUTE PROBABILITIES")

for state, count in sorted(logical_counts.items()):

    probability = (count / SHOTS) * 100

    print(
        state,
        routes[state]['path'],
        "Probability:",
        round(probability, 2),
        "%"
    )


# ==========================================================
# STEP 10: IDENTIFY OPTIMAL ROUTE
# ==========================================================

valid_states = ['00', '01', '10']

best_state = min(
    valid_states,
    key=lambda state: routes[state]['cost']
)

optimal_route = routes[best_state]['path']

optimal_cost = routes[best_state]['cost']

optimal_probability = (
    logical_counts.get(best_state, 0) / SHOTS
) * 100

print("\n================================")
print("FINAL OPTIMIZATION RESULTS")
print("================================")

print("Optimal Route:", optimal_route)

print("Minimum Route Cost:", optimal_cost)

print(
    "Optimal Route Probability:",
    round(optimal_probability, 2),
    "%"
)

print("QAOA Gamma:", gamma)

print("QAOA Beta:", beta)

print("Expected Cost:", optimization.fun)


# ==========================================================
# STEP 11: PLOT QAOA HISTOGRAM
# ==========================================================

plot_histogram(counts)

plt.title("QAOA Quantum Network Routing Results")

plt.show()


# ==========================================================
# STEP 12: PLOT ROUTE COST COMPARISON
# ==========================================================

route_names = [
    'A-B-D-F',
    'A-C-D-F',
    'A-C-E-F'
]

route_values = [12, 8, 9]

plt.figure(figsize=(8, 5))

plt.bar(route_names, route_values)

plt.xlabel("Network Routes")

plt.ylabel("Route Cost")

plt.title("Classical Network Route Cost Comparison")

plt.show()

print("\nPROJECT SIMULATION COMPLETED")