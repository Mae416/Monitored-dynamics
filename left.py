#!/usr/bin/env python3
import pickle
names = []  # becomes list of inputs
with open("variables.txt", 'r') as file:
    for line in file:
        names.append(float(line))
qubits=int(names[0])
seeds=int(names[1])
dt=int(names[2])
t=int(names[3])
single=float(names[4])
alpha=float(names[5])
e_left=[0]*qubit
with open('data.pkl', 'rb') as file:
  with open("left.pkl","ab") as left_file:
    for co in range(seeds):
      try:
        all_data=(pickle.load(file))
        for k in range(0,qubit):
          eb=0
          for n in range(0,k):
            b=all_data[n]
            if b!="x":
              if int(b)>=k:
                eb+=1
          e_left[k]=eb+e_left[k]
      except EOFError:
        break
    for i in range(len(e_left)):
      e_left[i]=e_left[i]/seeds
    pickle.dump(e_left, left_file)
