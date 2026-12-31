## Theory
An artificial walker takes $N$ sequential
steps with the direction of each step independent of the direction of the previous step.

$$
    (\Delta x_1,\Delta y_1), \ (\Delta x_2,\Delta y_2),\  ...\ ,(\Delta x_N,\Delta y_N)
$$

the radial distance $R$ from the starting point after $N$ steps is

$$
    R^2 = (\Delta x_1 + \Delta x_2 +...+\Delta x_N)^2+(\Delta y_1 + \Delta y_2 +...+\Delta y_N)^2
$$


$$
     = \Delta x_1^2 + \Delta x_2^2 +...+\Delta x_N^2+2\Delta x_1\Delta x_2+2\Delta x_1\Delta x_3+2\Delta x_2\Delta x_1+...+(x\rightarrow y)

$$

applying the expected value operator, since 

$$
    \langle \Delta x_i\Delta x_j\rangle = 0, \ (i\ne j)
$$

because they are independent:

$$
    \langle R^2 \rangle \approx \langle\Delta x_1^2 + \Delta x_2^2 +...+\Delta x_N^2 +\Delta y_1^2 + \Delta y_2^2 +...+\Delta y_N^2\rangle\\
$$

$$
    = \langle\Delta x_1^2 + \Delta y_1^2 \rangle + \langle\Delta x_1^2 + \Delta y_1^2 \rangle + ...\\
$$

$$
    = N \langle r^2 \rangle
$$

since $\sqrt{\langle R^2 \rangle}$ is $R_{rms}$, then

$$
    R_{rms} \approx \sqrt{N}\  r_{rms}
$$

If the walk is random (there is no privilege direction), then we expect that after a large number of steps the average vector distance from the origin will vanish:

$$
    \langle \textbf{R}\rangle = \langle x\rangle \textbf{i} + \langle y\rangle \textbf{j} \approx 0
$$

## Algorithm
1. Independently choose random values
for $\Delta x'$ and $\Delta y'$ in the range $[-1,1]$. Then normalize them so that each step is of unit length

$$
    \Delta x = \frac{1}{L} \Delta x',\quad\Delta y = \frac{1}{L} \Delta y',\quad L = \sqrt{\Delta x'^2+\Delta y'^2}
$$

2. Conduct a total number $K \approx \sqrt{N}$ of cycles.
3. Calculate the mean square distance $R^2$ using 

$$
    R^2 = (\Delta x_1 + \Delta x_2 +...+\Delta x_N)^2+(\Delta y_1 + \Delta y_2 +...+\Delta y_N)^2
$$

for each cycle and then take the average
of $R^2$ for all your $K$ cycles:

$$
    \langle R^2(N) \rangle = \frac{1}{K} \sum_{K = 1}^K R_{(K)}^2(N)
$$

4. Check the validity of the assumptions made in deriving the theoretical result 

$$
    R_{rms} \approx \sqrt{N}\  r_{rms}
$$

by checking how well 

$$
    \frac{\langle\Delta x_i\Delta y_j\rangle}{R^2}\approx0
$$

5. Plot the root-mean-square distance $R_{rms} = \sqrt{\langle R^2(N) \rangle}$ as a function of $\sqrt{N}$
