#Проаналізувати задану програму та зрозуміти її суть. Нарисувати
#блок-схему, яка описує реалізований алгоритм в заданій програмі.

A = [5, 3, 8, 0, 7, 2, 4, 1, 2, 4]
sum1 = 0
sum2 = 0
cnt = 0
for n in A:
    if (n > 4):
        sum1 = sum1 + n
    if (n < 4):
        sum2 = sum2 + n
    if (n == 4):
        cnt = cnt + 1
print(sum1)
print(sum2)
print(cnt)


#block-scheme:
import os
from graphviz import Digraph

os.environ["PATH"] += os.pathsep + r'C:\Program Files\Graphviz\bin'

dot = Digraph(comment='Array Processing Block Scheme', format='png')
dot.attr(rankdir='TB', splines='ortho', nodesep='0.5', ranksep='0.5')

#start & loop
dot.node('start', 'Start', shape='oval')
dot.node('init', 'A = [5, 3, 8, 0, 7, 2, 4, 1, 2, 4]', shape='parallelogram')
dot.node('loop', 'More items?', shape='diamond')

#conditions & actions
dot.node('cond1', 'n > 4 ?', shape='diamond')
dot.node('act1', 'sum1 = sum1 + n', shape='box')

dot.node('cond2', 'n < 4 ?', shape='diamond')
dot.node('act2', 'sum2 = sum2 + n', shape='box')

dot.node('cond3', 'n == 4 ?', shape='diamond')
dot.node('act3', 'cnt = cnt + 1', shape='box')

#output & end
dot.node('output', 'Print sum1, sum2, cnt', shape='parallelogram')
dot.node('end', 'End', shape='oval')

#edges
dot.edge('start', 'init')
dot.edge('init', 'loop')
dot.edge('loop', 'cond1', xlabel='Yes')
dot.edge('loop', 'output', xlabel='No')

dot.edge('cond1', 'act1', xlabel='Yes')
dot.edge('cond1', 'cond2', xlabel='No')
dot.edge('act1', 'cond2')

dot.edge('cond2', 'act2', xlabel='Yes')
dot.edge('cond2', 'cond3', xlabel='No')
dot.edge('act2', 'cond3')

dot.edge('cond3', 'act3', xlabel='Yes')
dot.edge('cond3', 'loop', xlabel='No')
dot.edge('act3', 'loop')

dot.edge('output', 'end')

#save png
script_dir = os.path.dirname(os.path.abspath(__file__))
output_path = os.path.join(script_dir, 'block_scheme')
dot.render(output_path, format='png', cleanup=True)