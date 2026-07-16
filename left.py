"""
this code reads through the .pkl produced by maina nd records the left geometry
if the input raw data was [6,x,x,x,x,x,0] the output for this particular time step would read [0,1,1,1,1,1,0]
equivalently, n1 is the size of the list it. of the out list and n2 is the size of N-n1. The numbers recorded relate to the numbe of bonds crossing over a partition of sub sizes n1 and n2.

in:  [6,x,x,x,x,x,0]
first out:  [()6,x,x,x,x,x,0] where () denotes n1
second :  [(6),x,x,x,x,x,0]
third:  [(6,x,)x,x,x,x,0]
"""




#!/usr/bin/env python3
import pickle
count=0
names = []  # becomes list of inputs

with open("variables.txt", 'r') as file:
    for line in file:
        names.append(float(line))

qubit=int(names[0])
seed=int(names[1])
dt=int(names[2])
t=int(names[3])
time= int(seed* (t/dt))
e_left=[0]*qubit

with open('data.pkl', 'rb') as file:
  with open("left.pkl","ab") as left_file:
    while count< time: # seeds * dt * t gives the total number of items in the list
        try:
          all_data=(pickle.load(file)) # loads in line by line
          count+=1
          for k in range(0,qubit): # across range given
            eb=0 # number of bonds across partioton for given configu
            for n in range(0,k): # from the left edge to the oint we are looking at
              b=all_data[n] # look at speific qubit
              if b!="x":
                if int(b)>k: # check if spot b is over the partition line
                  eb+=1 #if across add to the final count for one seed
            e_left[k]=eb
          pickle.dump(e_left, left_file)
        except EOFError:
            break
print("done")
