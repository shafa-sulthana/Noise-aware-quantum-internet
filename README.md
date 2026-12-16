Noise-Aware Quantum Internet: Entanglement Distribution and Optimal Network Routing Using QAOA

Project Overview

This project explores quantum communication and quantum optimization for improving the reliability and efficiency of quantum networks.

It combines Bell-state generation, entanglement swapping, quantum noise modelling, fidelity analysis, QUBO formulation, and the Quantum Approximate Optimization Algorithm (QAOA).

The project simulates a six-node quantum network and investigates how quantum noise affects entanglement quality while exploring optimization-based network routing.

Objectives

- Simulate a quantum network topology.
- Generate Bell states and study quantum entanglement.
- Demonstrate entanglement swapping.
- Model quantum noise using depolarizing errors.
- Calculate quantum-state fidelity.
- Formulate network routing as a QUBO problem.
- Implement QAOA for route selection.
- Compare quantum optimization results with classical solutions.

Network Topology

The simulated network contains six nodes:

A, B, C, D, E, and F.

Network connections and costs:

Connection| Cost
A-B| 4
A-C| 3
B-D| 5
C-D| 2
C-E| 4
D-F| 3
E-F| 2

Technologies Used

- Python
- Qiskit
- Qiskit Aer
- NumPy
- NetworkX
- SciPy
- Matplotlib
- Google Colab
- GitHub

Implementation

1. Quantum Network Topology

A six-node network was created to represent communication connections between quantum network nodes.

2. Bell-State Generation

A Bell state was generated using Hadamard and CNOT gates.

The measurement results were:

{'00': 514, '11': 486}

These results demonstrate the expected correlations of a Bell state.

3. Entanglement Swapping

Entanglement swapping was simulated using two Bell pairs and a Bell-state measurement.

The experiment demonstrated the correlations associated with entanglement swapping.

4. Quantum Noise Modelling

Depolarizing noise was introduced into the quantum circuit.

The noisy simulation produced:

{'01': 32, '10': 36, '00': 965, '11': 967}

Unexpected measurement outcomes demonstrate the effect of noise on quantum-state correlations.

5. Quantum Fidelity Calculation

The ideal Bell state was compared with the noisy quantum state using density matrix simulation.

Obtained fidelity:

- Fidelity: 0.93875
- Fidelity percentage: 93.875%

6. QUBO Formulation

The network routing problem was converted into a Quadratic Unconstrained Binary Optimization model.

The classical validation identified the minimum-cost route:

A → C → D → F

Total cost:

8

7. QAOA-Based Route Optimization

A two-qubit QAOA demonstration was implemented to select among three candidate routes.

The optimization used COBYLA to optimize QAOA parameters.

The route-selection model was:

Binary State| Route| Cost
00| A-B-D-F| 12
01| A-C-D-F| 8
10| A-C-E-F| 9
11| Invalid| 100

The QAOA circuit was used to estimate the probabilities of selecting each route.

Note: The two-qubit implementation is a compact candidate-route selection model rather than a direct implementation of the full edge-based network QUBO.

Expected Outcome

The project demonstrates:

- Quantum entanglement generation.
- Entanglement swapping simulation.
- Noise effects on quantum communication.
- Quantum fidelity evaluation.
- Mathematical optimization of network routing.
- QAOA-based route selection.

Future Scope

- Extend the network to more nodes.
- Implement full edge-based QUBO routing.
- Study different quantum noise channels.
- Investigate entanglement purification.
- Explore quantum error correction.
- Compare QAOA with additional classical optimization algorithms.
- Investigate multi-hop quantum network routing.

Conclusion

This project combines quantum communication simulation and quantum optimization to investigate quantum network reliability and routing.

The results demonstrate Bell-state correlations, entanglement swapping, the effects of depolarizing noise, and high-fidelity quantum-state simulation.

The QAOA implementation provides an initial framework for optimization-based route selection in quantum networks.

Conclusion

The project demonstrates the integration of quantum communication simulation and quantum optimization for quantum network applications.

Bell-state generation and entanglement swapping were simulated using Qiskit. Depolarizing noise was introduced to investigate its effect on quantum-state correlations. The noisy-state fidelity was calculated as 93.875%.

Furthermore, network routing was formulated as a QUBO optimization problem and a two-qubit QAOA implementation was developed to select among candidate routes.

The project provides a foundation for exploring noise-aware quantum network optimization and more advanced quantum routing algorithms.

Author

Shaik Shafa Sulthana

Electronics and Communication Engineering
Minor Degree in Quantum Technology