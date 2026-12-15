a = float(input("Enter a: "))
b = float(input("Enter b: "))
c = float(input("Enter c: "))

#a*x**2 + b*x + c
D = b**2 - 4*a*c
if D > 0:
    x1 = (-b + D**0.5) / (2*a)
    x2 = (-b - D**0.5) / (2*a)
elif D == 0:
    x1 = -b / (2*a)
    x2 = x1
else:
    print("No real roots")
    x1 = None
    x2 = None
    
print(f"Roots: x1 = {x1}, x2 = {x2}")



import os
from graphviz import Digraph

os.environ["PATH"] += os.pathsep + r'C:\Program Files\Graphviz\bin'

dot = Digraph(comment='block_scheme4', format='png')
dot.attr(rankdir='TB', splines='ortho', nodesep='0.5', ranksep='0.5')

#start
dot.node('start', 'Start', shape='oval')

#input
dot.node('input', 'Input a, b, c', shape='parallelogram')

#conditions
dot.node('cond1', 'D > 0 ?', shape='diamond')
dot.node('act1', 'Calculate x1, x2', shape='box')

dot.node('cond2', 'D == 0 ?', shape='diamond')
dot.node('act2', 'Calculate x1 = x2', shape='box')

dot.node('cond3', 'D < 0 ?', shape='diamond')
dot.node('act3', 'Print "No real roots"', shape='parallelogram')

#output
dot.node('output', 'Print x1, x2', shape='parallelogram')

#end
dot.node('end', 'End', shape='oval')

#edges
dot.edge('start', 'input')
dot.edge('input', 'cond1')
dot.edge('cond1', 'act1', xlabel='Yes')
dot.edge('cond1', 'cond2', xlabel='No')
dot.edge('cond2', 'act2', xlabel='Yes')
dot.edge('cond2', 'cond3', xlabel='No')
dot.edge('cond3', 'act3', xlabel='Yes')
dot.edge('act1', 'output')
dot.edge('act2', 'output')
dot.edge('act3', 'end')
dot.edge('output', 'end')

#save png
script_dir = os.path.dirname(os.path.abspath(__file__))
output_path = os.path.join(script_dir, 'block_scheme')
dot.render(output_path, format='png', cleanup=True)