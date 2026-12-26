
import scipy.stats as stat
import numpy as np
n = eval(input("Enter Number of Trials : "))
p = eval(input("Enter The Probability of Success : "))
x = eval(input("Enter Number of Successes : "))
Binomial=stat.binom.pmf(x,n,p)
Geometric=stat.geom.pmf(x,p)
print("The Binomail Distribution is : ",round(Binomial,5))
print("The Geometric Distribution is : ",round(Geometric,5))


