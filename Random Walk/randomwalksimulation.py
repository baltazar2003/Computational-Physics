import random as rnd
import math
import matplotlib.pyplot as plt

n = 5000
N = list(range(n,0,-10))
aRs = []
cond = []
for j in N:
    Rs = []
    pr = []
    K = int(math.sqrt(j))
    for _ in range(K):
        xp = [rnd.uniform(-1,1) for _ in range(j)]
        yp = [rnd.uniform(-1,1) for _ in range(j)]
        L = [math.sqrt(xp[i]**2+yp[i]**2) for i in range(j)]
        x = [(1/L[i])*xp[i] for i in range(j)]
        y = [(1/L[i])*yp[i] for i in range(j)]
        pr = [x[k] * y[k + 1] for k in range(j - 1)]
        apr = sum(pr) / (j-1) if j > 1 else 0
        cond.append(apr/(sum(x)**2+sum(y)**2))
        Rs.append(sum(x)**2+sum(y)**2)
    aRs.append((1/K) * sum(Rs))

#Step 5
aRss = [math.sqrt(i) for i in aRs]
Ns = [math.sqrt(i) for i in N]

#Plots
plt.figure()
plt.plot(Ns, aRss, color='blue', marker='o')
plt.title('Distance vs Steps')
plt.xlabel(r"$\sqrt{N}$")
plt.ylabel(r"$R_{rms}$")
plt.grid(True)

plt.savefig('grafica_1.pdf', bbox_inches='tight')
plt.close()

#Condition
plt.figure()
plt.plot(cond, color='red', marker='s')
plt.title('Condition')
plt.ylabel(r"$\frac{\langle\Delta x_i\Delta y_j\rangle}{R^2}$")
plt.xlabel("Cycle")
plt.grid(True)

plt.savefig('grafica_2.pdf', bbox_inches='tight')
plt.close()





