import os
import numpy as np
import yaml

cwd = os.getcwd() # current working directory. Will be something like "/path/to/where/you/are/on/the/cluster"


L = 25
maxdim = 600
folder = f"L{L}_pbc_m{maxdim}_gs"
os.mkdir(cwd+"/"+folder) # Creating a folder in the current working directory named something like "L25_pbc_m600_gs"

steps = 41
dg = .01
gs = np.round(np.arange(.25, .75+dg/2, dg), 4)
parities = {"even": 1,
            "odd": -1}
nstates = 5
bc = "PBC"
kdim = 20
nsweeps = 40
cutoff = 1E-8
energy_tol = 1E-8
noise = [1e-9, 1e-9, 1e-6, 1e-6, 1e-5, 1e-5,
         1e-5, 1e-5, 1e-5, 1e-5, 1e-5, 1e-5,
         1e-6, 1e-7, 1e-8, 1e-9, 0.0]

for g in gs:
    for p in parities:
        dirname = cwd + "/" + folder + f"/L{L}_g{g}_p_{p}"
        os.mkdir(dirname) # creating a folder like "cwd/L25_pbc_m600_gs/L25_g0.1_p_even
        data = {"L": L,
                "bc": bc,
                "parity": parities[p],
                "t": float(1.0),
                "g": float(g),
                "nstates": nstates,
                "fname": dirname+"/output.h5",
                "dmrg_params": {"nsweeps": nsweeps,
                                "m": maxdim,
                                "cutoff": cutoff,
                                "dmrg_tol": energy_tol,
                                "noise": noise,
                                "eigsolve_krylovdim": kdim,
                                }
                }
        with open(dirname + "/input.yml", 'w') as f: # creating a file called "input.yml" in that folder
            yaml.dump(data, f, sort_keys=False)
        print("This data: ")
        print(data)
        print("Dumped data to file : {}".format(dirname + "/input.yml"))
        print()
