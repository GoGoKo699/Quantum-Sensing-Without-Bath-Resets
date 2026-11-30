# Resolving a hidden frequency shift with exchange

The static hidden-shift model has a probe and a bath qubit with sensing Hamiltonian

```math
H_\omega=(\omega I_E+g Z_E)\otimes Z_P,
```

where the bath coupling $`g\ne0`$ is known. The sensing Hamiltonian is the unitary case of the [conserved-sector model](global_ambiguity.md). During sensing the bath $`Z`$ sector is conserved. Enlarge the interface by permitting a separately scheduled, frequency-independent partial-SWAP contact with transfer probability at least $`p>0`$. The angle and its sign can be unknown and can drift. The exchange contacts are charged separately from sensing exposure. Each call implements the partial-SWAP alone, with no simultaneous sensing drift. Assume access to individual calls in chronological order, with no pulse-sign side record or coherent control of the call. The bath itself stays in the device and all preparations and measurements are on the probe.

## Fixed-budget risk and exact heralding

Suppose $`\omega`$ lies in a known compact interval $`I`$ with midpoint $`\omega_0`$ and diameter $`D>0`$. Choose a fixed Ramsey duration $`t`$ with $`Dt\le\pi/4`$. In a sector $`s=\pm1`$, a probe prepared along $`X`$ acquires a relative phase at angular rate $`2(\omega+sg)`$. Adjust the final probe equatorial quadrature by the known reference phase $`2(\omega_0+sg)t`$ to obtain a sign with mean $`\sin[2(\omega-\omega_0)t]`$. Clip the mean of $`N`$ such signs to the promised sine range and invert. The inverse is Lipschitz there with constant at most $`\sqrt2/(2t)`$, and the probe signs conditioned on the sector have variance of their empirical mean at most $`1/N`$. The resulting conditional squared risk is at most $`1/(2Nt^2)`$.

A blind protocol uses $`K`$ exchange contacts before any interrogation. Prepare a fresh $`+Z`$ probe for each contact, then discard it. For an exchange angle $`\theta_j`$, the bath Kraus operators are $`A=\cos\theta_j I_E-i\sin\theta_j|+\rangle\langle+|`$ and $`B=-i\sin\theta_j|+\rangle\langle-|`$. The $`-`$ population of $`A\rho_E A^\dagger+B\rho_E B^\dagger`$ is therefore exactly $`(1-p_j)\langle-|\rho_E|-\rangle`$, where $`p_j=\sin^2\theta_j`$. The sign of the exchange angle affects coherences, which cannot contribute to the later Ramsey record because the sensing dynamics conserve the sectors and the terminal bath is traced out. Use the $`s=+1`$ correction for all $`N`$ Ramsey shots. The squared risk is at most

```math
\frac{1}{2Nt^2}+D^2(1-p)^K.
```

A recorded alternative prepares a fresh privately randomized $`Z`$ eigenstate $`|s\rangle`$, makes one exchange contact, and measures the probe along $`Z`$. With the convention $`U_\theta=\cos\theta\, I-i\sin\theta\, S`$, where $`S`$ swaps the probe and bath, the conditional bath operator for an opposite result is $`-i\sin\theta\,|s\rangle\langle -s|`$. On success the bath is exactly in $`|s\rangle`$. The probability of the opposite outcome is $`\sin^2\theta\,\langle-s|\rho_E|-s\rangle`$. The incoming bath has the same conditional state for either private sign, so the probability averaged over the sign is at least $`p/2`$ conditional on the whole past. Repeat until the first success, then turn off exchange and use its sector label for every Ramsey shot. The expected number of contacts is at most $`2/p`$. With a hard cap $`K`$ and the interval midpoint as fallback, squared risk is at most $`1/(2Nt^2)+D^2(1-p/2)^K`$. The recorded outcome certifies the exact sector at a stopping time. Blind pumping gives the stronger fixed-budget error bound.

With a cap of $`K`$ contacts, either protocol uses at most $`Nt`$ exposure and $`O(K+N)`$ probe preparations, with at most one readout per preparation. Charge the duration of exchange as well when it is part of elapsed time.

## Matching collision penalty across the alias

Suppose $`I`$ contains $`c-g`$ and $`c+g`$ for some $`c`$. A hard case chooses each of the at most $`K`$ exchange angle signs independently and uniformly at magnitude $`\arcsin\sqrt p`$. Average over these nuisance signs. Each exchange call then acts exactly as the mixture $`(1-p)\mathrm{id}+p\,\mathrm{Ad}_{\rm SWAP}`$, even on a state entangled with an accessible reference. For any protocol that schedules contacts based on its classical record, pre-sample $`K`$ mixture coins and ignore any unused coins. On the event that all coins select identity, of weight $`(1-p)^K`$, every probe operation is allowed in the original conserved-sector access model. Starting the bath at $`I_E/2`$, the two frequencies share the same record from the branch in which the effective probe frequency is $`c`$, of half the all-identity weight. This reasoning allows arbitrary local controls and accessible ancillas during sensing.

For an estimator $`x`$, the mean of its two squared errors at $`c-g,c+g`$ is $`(x-c)^2+g^2`$. The shared subdistribution therefore forces worst-case risk at least

```math
\frac{g^2}{2}(1-p)^K.
```

The random signs are a distribution over admissible deterministic schedules, so the bound applies to the worst-case guarantee. For $`0\lt p\lt1`$, the collision budget for a uniform $`O(1/N)`$ risk across the alias has order $`\log N/[-\log(1-p)]`$ as $`N`$ grows. In weak exchange this is order $`p^{-1}\log N`$. One blind contact suffices at $`p=1`$. The original obstruction persists with the original access. The change is the separately supplied exchange, which changes the conserved sector before sensing while the parameter still acts only on the probe.

## Attribution

The population contraction used for blind pumping is a case of [partial-SWAP homogenization](https://doi.org/10.1103/PhysRevA.65.042105). [Volya and Mishra, Section II.E](https://doi.org/10.1109/TQE.2024.3358193) use an orthogonal ancilla outcome to herald state preparation under an engineered exchange. In [Quantum-Collision-Memory-Readout](https://github.com/GoGoKo699/Quantum-Collision-Memory-Readout/blob/c46e3f268d6e9bac7310b9bbc64acf2224548197/science/retained-bath-tomography.md), a flip heralds a known input to an unknown bath channel. Here the certified sector supplies the Ramsey phase reference, and the unknown-angle-sign model gives matching worst-case exchange costs across the hidden frequency shift.
