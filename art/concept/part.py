"""python3 art/concept/part.py <folder> <function of golden.py>: one sheet alone."""
import sys, runpy
F, *N = sys.argv[1:]; sys.argv = ['golden.py', F]; g = runpy.run_path(__file__.replace('part', 'golden'), run_name='golden')
for n in N: g[n]()
