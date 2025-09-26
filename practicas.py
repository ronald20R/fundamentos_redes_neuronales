import numpy as np
import pandas  as pd


#vectores

a = np.array([1,2,3])
b = np.array([4,5,6])

#producto punto 

dot_product = np.dot(a,b)

#o simplemente a @ b
dot_product1 = a@b

print(f"a@b={dot_product1}")

#Norma 
norm_a = np.linalg.norm(a)

print(f"a.b = {dot_product}")



print(f"||a||={norm_a:.2f}")
