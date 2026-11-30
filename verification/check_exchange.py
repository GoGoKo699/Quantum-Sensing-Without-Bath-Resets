#!/usr/bin/env python3
"""Check the exchange, herald and Ramsey identities for the retained qubit."""

import numpy as np


IDENTITY = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z = np.diag([1, -1]).astype(complex)
SWAP = np.eye(4, dtype=complex)[[0, 2, 1, 3]]
SIGNS = (-1, 1)
ATOL = 2e-13


def projector(observable, sign):
    return (IDENTITY + sign * observable) / 2


def conjugate(operator, state):
    return operator @ state @ operator.conj().T


def partial_swap(angle):
    return np.cos(angle) * np.eye(4) - 1j * np.sin(angle) * SWAP


def trace_probe(joint):
    return np.trace(joint.reshape(2, 2, 2, 2), axis1=0, axis2=2)


def probe_outcome(observable, sign, joint):
    projection = np.kron(projector(observable, sign), IDENTITY)
    return trace_probe(conjugate(projection, joint))


def check_pumping_and_heralds(rng):
    bath_states = [projector(observable, sign) for observable in (X, Y, Z) for sign in SIGNS]
    for _ in range(50):
        matrix = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))
        state = matrix @ matrix.conj().T
        bath_states.append(state / np.trace(state))

    for initial in bath_states:
        bath = initial
        wrong_population = bath[1, 1].real
        angles = (0, *rng.uniform(-np.pi, np.pi, 8), -np.pi / 2)
        for angle in angles:
            contact = partial_swap(angle)
            transfer = np.sin(angle) ** 2
            herald_probability = 0.0
            for sign in SIGNS:
                incoming = projector(Z, sign)
                output = conjugate(contact, np.kron(incoming, bath))
                branch = probe_outcome(Z, -sign, output)
                weight = transfer * np.trace(projector(Z, -sign) @ bath).real
                np.testing.assert_allclose(branch, weight * incoming, atol=ATOL, rtol=0)
                herald_probability += weight / 2
                if sign == 1:
                    pumped = trace_probe(output)
            np.testing.assert_allclose(herald_probability, transfer / 2, atol=ATOL, rtol=0)
            wrong_population *= 1 - transfer
            np.testing.assert_allclose(pumped[1, 1], wrong_population, atol=ATOL, rtol=0)
            bath = pumped

    print(f"Blind pumping and exact flip heralds: {len(bath_states)} initial baths")


def check_sign_average(rng):
    for _ in range(50):
        vector = rng.normal(size=8) + 1j * rng.normal(size=8)
        vector /= np.linalg.norm(vector)
        state = np.outer(vector, vector.conj())
        angle = rng.uniform(-np.pi, np.pi)
        plus = np.kron(partial_swap(angle), IDENTITY)
        minus = np.kron(partial_swap(-angle), IDENTITY)
        averaged = (conjugate(plus, state) + conjugate(minus, state)) / 2
        swapped = conjugate(np.kron(SWAP, IDENTITY), state)
        expected = np.cos(angle) ** 2 * state + np.sin(angle) ** 2 * swapped
        np.testing.assert_allclose(averaged, expected, atol=ATOL, rtol=0)

    print("Equal-angle sign average: 50 joint states with an accessible reference")


def check_ramsey_sector(rng):
    for _ in range(60):
        frequency, reference, shift = rng.uniform(-1, 1, 3)
        duration = rng.uniform(0, 0.7)
        hamiltonian = np.kron(Z, frequency * IDENTITY + shift * Z)
        unitary = np.diag(np.exp(-1j * duration * np.diag(hamiltonian)))
        for sector in SIGNS:
            bath = projector(Z, sector)
            correction = 2 * (reference + sector * shift) * duration
            observable = -np.sin(correction) * X + np.cos(correction) * Y
            joint_output = conjugate(unitary, np.kron(projector(X, 1), bath))
            mean = 0.0
            for sign in SIGNS:
                outcome_bath = probe_outcome(observable, sign, joint_output)
                weight = np.trace(outcome_bath).real
                np.testing.assert_allclose(outcome_bath, weight * bath, atol=ATOL, rtol=0)
                mean += sign * weight
            expected = np.sin(2 * (frequency - reference) * duration)
            np.testing.assert_allclose(mean, expected, atol=ATOL, rtol=0)

    print("Phase correction and bath-sector preservation: 120 Ramsey settings")


def main():
    rng = np.random.default_rng(1719)
    check_pumping_and_heralds(rng)
    check_sign_average(rng)
    check_ramsey_sector(rng)


if __name__ == "__main__":
    main()
