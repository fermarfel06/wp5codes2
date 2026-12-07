<<<<<<< HEAD
import numpy as np
import math



#initialize variables using numpy or whatever

#dimensions, r, t, p, stresses


def main():
    lowest_k()
    buckling = column_buckling(r,t,p,E,A,L)
    shell = shell_buckling(r,t,p,E,I,A,L)
    min = min(shell,buckling)
    optimize()


def column_buckling():
    pass

def shell_buckling():
    pass

def lowest_k():


def euler():
    pass

def gradient():
    pass
    

def optimize():
    gradient()
    euler()
    pass


main()
=======
import numpy as np


#initialize variables using numpy or whatever

#dimensions, r, t, p, stresses


def main():
    lowest_k()
    column_buckling(r,t,p,E,A,L)
    shell_buckling(r,t,p,E,I,A,L)
    

>>>>>>> 6620a87eefeea6e9a9f6de48e4eef298984a0ea3
