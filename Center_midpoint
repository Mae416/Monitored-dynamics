#!/usr/bin/env python3
import pickle
count=0
m=1000
e_center=[0]*int(m)
with open('data.pkl', 'rb') as file:
    with open("center.pkl","ab") as center_file:
      for i in range(0,40000): # seeds * dt * t 
        try:
          all_data=(pickle.load(file))
          count+=1
          d=0
          for j in range(0,int(m)): 
            eb=0 
            a=int(m-d)
            b=int(m+d)
            for l in range(a,b): 
              c=all_data[l] 
              if c!="x":
                if int(c)>(b-1):
                  eb+=1
                if int(c)<a:
                  eb+=1
            e_center[j]=eb
            d+=1
          pickle.dump(e_center, center_file)
        except EOFError:
          break
