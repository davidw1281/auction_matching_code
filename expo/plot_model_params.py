import matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator

epsilons = [0.1, 0.05, 0.01, 0.005, 0.002, 0.001]

nf = {'c': [9, 20, 536, 2185, 15195, 35617],
      'A': [20, 70, 1051, 3460, 10842, 43069],
      'k': [4.38e-3, 4.9e-3, 3.98e-4, 1.5e-4, 6.72e-5, 1.32e-3]}

accl = {'c': [8, 25, 191, 1194, 5397, 10842],
        'A': [21, 64, 1363, 4279, 18818, 62946],
        'k': [4e-3, 1.82e-3, 4.55e-4, 1.28e-4, 8.43e-5, 1.04e-4]}

nf['A+c'] = [a + c for a, c in zip(nf['A'],   nf['c'])]
accl['A+c'] = [a + c for a, c in zip(accl['A'], accl['c'])]

improvement = [nf_sat - accl_sat for nf_sat, accl_sat in zip(nf['A+c'], accl['A+c'])]

params = [
    ('c', 'Baseline $c$'),
    ('A', 'Saturation Amplitude $A$'),
    ('k', 'Saturation Rate $k$'),
    ('improvement', 'Plateau Improvement $I$'),
]

for key, ylabel in params:
    plt.figure()
    if key == 'improvement':
        plt.plot(epsilons, improvement, color='purple', marker='o')
    else:
        plt.plot(epsilons, nf[key],   color='red',   marker='o', label='NF')
        plt.plot(epsilons, accl[key], color='green', marker='o', label='ACCL')
        plt.legend()
    plt.xscale('log')

    if key == 'k':
        plt.yscale('log')
        plt.gca().yaxis.set_minor_locator(FixedLocator([10**-3.5, 10**-2.5, 10**-1.5]))
        plt.gca().yaxis.grid(True, which='minor', alpha=0.3)

    plt.gca().invert_xaxis()
    plt.xlabel('Precision Parameter $\\epsilon$')
    plt.ylabel(ylabel)
    plt.title(f'{ylabel} vs Precision Parameter $\\epsilon$')
    plt.gca().xaxis.set_minor_locator(FixedLocator([10**-1.5, 10**-2.5]))
    plt.grid(True, which='major', alpha=0.3)
    plt.gca().xaxis.grid(True, which='minor', alpha=0.3)
    plt.show()