import random
pair_list=[]
pairlist= []
qubits=int(10)#sys.arg[0] #input number of qubits,
j=42#sys.arg[1]#random seed
counts_step=5#sys.arg[2] #number of counts before printig list
bond_step=5#sys.arg[3] #how often to print bonds across
runs=11#sys.arg[4] #number of runs
random.seed(j)#input some int for seed
single=0#sys.arg[5] #probability (>1) of testing a signle site vs double
alpha=0.01#decay rate (>1) used in 1/r^alpha to find drop off of r rate acceptance 
randlist=[]#list of accepted r values between sites
name="runseed"+str(j)+","+str(single)+","+str(alpha)#name of txt file created for run


m=int(qubits/2)#halfway point of data set
counts=0#number of counts
bonds=0#number of across bonds for final state

def create_(i):#builds lists based off of qubit in put
    for i in range(qubits):
        pair_list.append(i)
        pairlist.append("x")
        
def add_one():#counts the steps
    global counts
    global counts_step
    counts=int(counts)
    counts+=1
    if counts%counts_step==0:#prints list for step
        print(pair_list)#instead of print-have save to file- this seems ike it may only be useful for checking early data sets
        print(pairlist, end='\n')#
    if counts%bond_step==0:#prints number of across bonds per step
       #with open(name,"a") as file: #append to a file for every bond per step
           #file.write(bonds)

def across(j):#counts bonds across
    global bonds
    global counts
    bonds=int(bonds)
    if j==-1: 
        bonds-=1
    if j==1:
        bonds+=1



def test_1site(s):
    global m#check one site, if in bond break, else do nothing
    j=pairlist[s]
    if j!="x":
        pairlist[s]="x"
        pairlist[j]="x"
        if s>m and j<=m or s<=m and j>m:
            across(-1)
    add_one()

               
def test_2site(s,l):
    global m
    a=pairlist[s]
    b=pairlist[l]
    if s==l:
        add_one() #this step is arbitrary as this event is accounted for in main
    else:
        if a=="x" and b=="x":#if both sites are unpaired, pair them
            pairlist[s]=l
            pairlist[l]=s
            s=int(s)
            l=int(l)
            if s<=m and m<l:
                across(1)
            if l<=m and m<s:
                across(1)
            add_one()
         
        if a!="x" and b!="x": #if both are in pairs, swap them #if sites are already paired it still counts as a step
            pairlist[s]=l
            pairlist[l]=s
            pairlist[a]=b
            pairlist[b]=a
            a=int(a)
            b=int(b)
            if s<=m and a>m or s>m and a<=m:#bools to test across sites
                across(-1)
            if l<=m and b>m or l>m and b<=m:
                across(-1)
            if s<=m and l>m or s>m and l<=m:
                across(1)
            if a<=m and b>m or a>m and b<=m:
                across(1)
            add_one()
       
        if a=="x" and b!="x": #if one is single, another in a bond, swap them
            pairlist[l]=s
            pairlist[s]=l
            pairlist[b]="x"
            b=int(b)
            if l<=m and b>m or l>m and b<=m:
                across(-1)
            if s<=m and l>m or s>m and l<=m:
                across(1)
            add_one()

        if a!="x" and b=="x": #same as if one is single, other is not but swapped order
            pairlist[l]=s
            pairlist[s]=l
            pairlist[a]="x"
            a=int(a)
            if s<=m and a>m or s>m and a<=m:
                across(-1)
            if s<=m and l>m or s>m and l<=m:
                across(1)
            add_one()
   
   
if __name__ == "__main__":
    create_(qubits)
    #with open(name,"w") as file: file.write("")#open a text file to collect data
#     print(pair_list)#tests
#     print(pairlist)
#     print(qubits)
    for i in range(0,runs):
         p=random.randint(0,100)#choose random number
        
         if p>=(single*100):#if p is greater than single pen, accepted to check two site
            a=random.randint(0,qubits-1)#choose two random sites
            b=random.randint(0,qubits-1)
            #print("a=",a)
            #print("b=",b)
            r=abs(a-b)#distance of sites
            if a==b:
                add_one()#happens if we are testing two sites and they are the same space, add a count and throw away
            if a!=b:
                accept= (1/(r**alpha))*100#acceptance rate of sites, decay rate for distance
                g=random.randint(0,100)#generate random number
                if g <= accept:#if this is true, it is w/i accepance and the sites are tested.()
                    randlist.append(r)#distance is added to a list
                    test_2site(a,b)
                else:
                    add_one()#if distance is too large, counted and skipped
         else:
             test_1site(random.randint(0,qubits-1))#if two sites are not tested, one is
    #print(randlist)#check list of accepted r values
#                 
#        test_1site(random.randint(0,qubits-1))
#        test_2site(random.randint(0,qubits-1),random.randint(0,qubits-1))

       

