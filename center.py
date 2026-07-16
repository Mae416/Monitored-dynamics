"""
This code runs through the data.pkl file and determines the center configuration 
if the input raw data was [6,x,x,x,x,x,0] the output for this particular time step would read [0,0,0]
equivalently, n1 is the size of the list it, is is half the length of the subsystem, if i is 1, the substsem is 2 wide from the center. of the out list and n2 is the size of N-n1. 
The numbers recorded relate to the numbe of bonds crossing over a partition of sub sizes n1 and n2. Note these subsystems begin form the center rather than the ;eft side

in:  [6,x,x,x,x,0]
first out:  [6,x,[)x,x,x,0] where () denotes n1
second :  [6,x,[x),x,x,0]
third:  [6[,x,x,x,x),0]
"""


#!/usr/bin/env python3
import pickle
count=0
with open("variables.txt", 'r') as file:
    for line in file:
        names.append(float(line))

qubit=int(names[0])
seeds=int(names[1])
dt=int(names[2])
t=int(names[3])
m=qubit/2
time= int(seeds* (t/dt))
total = []
e_center=[0]*int(m)

with open('data.pkl', 'rb') as file:
    with open("center.pkl","ab") as center_file:
      while count<time: # seeds * dt * t gives the total number of items in the list
        try:
          all_data=(pickle.load(file))
          count+=1
          d=0
          for j in range(0,int(m)): #looking at the center!
            eb=0 # number of bonds across partioton for given configu
            a=int(m-d)
            b=int(m+d)
            for l in range(a,b): # from the center out
              c=all_data[l] # look at speific qubit
              if c!="x":
                if int(c)>(b-1): # check if c is over the partition line
                  eb+=1
                if int(c)<a: # check if c is under the partition line
                  eb+=1
            e_center[j]=eb
            d+=1
          pickle.dump(e_center, center_file)
        except EOFError:
            break
print("done cener")
