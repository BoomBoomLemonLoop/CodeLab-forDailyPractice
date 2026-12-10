from html import escape
from io import BytesIO
from pathlib import Path

import numpy as np

COLORS = dict(boundary='#EA8A23', known='#2878C8', current='#009E95',
              done='#D8EAF8', future='#EEF1F5', ink='#24364B', grid='#DCE3EB')
INITIAL = (1., 1., 2., 2., 1., 1., 1.)


def node_ink(state):
    return 'white' if state in ('known', 'current', 'boundary') else COLORS['ink']


def solve_ftbs(courant=0.5, initial=INITIAL, layers=5, inflow=1.):
    """FTBS for valid inputs, with history[n, i] stored at every time level."""
    history = np.empty((layers, len(initial)), dtype=float)
    history[0] = initial
    history[1:, 0] = inflow
    for n in range(1, layers):
        old = history[n - 1]
        history[n, 1:] = (1 - courant) * old[1:] + courant * old[:-1]
    return history


def exact_hat(x, time):
    """Exact c=1 translation with background 1 extended outside the domain."""
    foot = np.asarray(x) - time
    return np.where((foot >= 1.5) & (foot <= 3.5), 2., 1.)


class Scene:
    """Draw each primitive once and generate both editable vector formats."""
    def __init__(self, width, height, export_drawio=True):
        self.width, self.height = width, height
        self.svg_parts, self.cells = [], []
        self.export_drawio, self.arrow_colors = export_drawio, set()

    def _cell(self, attributes, geometry):
        if self.export_drawio:
            self.cells.append(f'<mxCell id="{len(self.cells)+2}" parent="1" {attributes}><mxGeometry as="geometry" {geometry}</mxCell>')

    def _vertex(self, x, y, w, h, label, style):
        self._cell(f'vertex="1" value="{escape(label, quote=True)}" style="{style}"',
                   f'x="{x}" y="{y}" width="{w}" height="{h}"/>')

    def _svg_text(self, x, y, label, size, color):
        self.svg_parts.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}">{escape(label)}</text>')

    def line(self, x1, y1, x2, y2, color=COLORS['grid'], arrow=False, width=1.5):
        marker = f' marker-end="url(#arrow-{color.lstrip("#")})"' if arrow else ''
        if arrow:
            self.arrow_colors.add(color)
        self.svg_parts.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{width}"{marker}/>')
        self._cell(f'edge="1" style="endArrow={"classic" if arrow else "none"};strokeColor={color};strokeWidth={width};"',
                   f'relative="1"><mxPoint x="{x1}" y="{y1}" as="sourcePoint"/><mxPoint x="{x2}" y="{y2}" as="targetPoint"/></mxGeometry>')

    def text(self, x, y, label, size=16, color=COLORS['ink']):
        self._svg_text(x, y, label, size, color)
        w, h = max(100, len(label)*size*0.65), size+12
        self._vertex(x-w/2, y-size, w, h, label,
                     f'text;html=0;align=center;verticalAlign=middle;fontSize={size};fontColor={color};')

    def node(self, x, y, label, kind, radius=23):
        fill, ink = COLORS[kind], node_ink(kind)
        self.svg_parts.append(f'<circle cx="{x}" cy="{y}" r="{radius}" fill="{fill}" stroke="{fill}"/>')
        self._svg_text(x, y+5, label, 14, ink)
        self._vertex(x-radius, y-radius, 2*radius, 2*radius, label,
                     f'ellipse;html=0;fillColor={fill};strokeColor={fill};fontColor={ink};fontSize=14;')

    def svg(self):
        markers = ''.join(f'<marker id="arrow-{color.lstrip("#")}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10Z" fill="{color}"/></marker>' for color in sorted(self.arrow_colors))
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.width}" height="{self.height}" viewBox="0 0 {self.width} {self.height}" role="img" aria-label="FTBS space-time computational diagram">'
                f'<defs>{markers}</defs>'
                '<rect width="100%" height="100%" fill="white"/><g font-family="Arial, DejaVu Sans, sans-serif" text-anchor="middle">'
                + ''.join(self.svg_parts) + '</g></svg>')

    def drawio(self):
        return (f'<mxfile host="app.diagrams.net"><diagram name="FTBS Stencil" id="ftbs-stencil"><mxGraphModel page="1" pageWidth="{self.width}" pageHeight="{self.height}" background="#FFFFFF" math="0"><root>'
                '<mxCell id="0"/><mxCell id="1" parent="0"/>' + ''.join(self.cells) + '</root></mxGraphModel></diagram></mxfile>')


def stencil_scene():
    s = Scene(940, 570)
    s.text(470, 38, 'FTBS  |  Computational Stencil', 25)
    s.text(470, 68, 'Forward in time · Backward in space · c > 0', 16)
    xs, ys = [230,390,550,710], [410,280,150]
    for x in xs:
        s.line(x,125,x,430)
    for y in ys:
        s.line(160,y,765,y)
    s.line(160,450,810,450,COLORS['ink'],True,2)
    s.line(160,450,160,110,COLORS['ink'],True,2)
    s.text(830,455,'x',22); s.text(155,96,'t',22)
    for x,label in zip(xs,['i − 2','i − 1','i','i + 1']):
        s.text(x,480,label)
    for y,label in zip(ys,['n − 1','n','n + 1']):
        s.text(115,y+5,label)
    for x in xs:
        for y in ys:
            if (x, y) not in [(390, 280), (550, 280), (550, 150)]:
                s.node(x, y, '', 'future', 8)
    s.line(415,260,516,179,COLORS['known'],True,3)
    s.line(550,247,550,193,COLORS['known'],True,3)
    s.node(390,280,'uᵢ₋₁ⁿ','known',29)
    s.node(550,280,'uᵢⁿ','known',29)
    s.node(550,150,'uᵢⁿ⁺¹ ?','current',37)
    s.line(390,365,550,365,COLORS['ink'])
    for x in [390,550]: s.line(x,359,x,371,COLORS['ink'])
    s.text(470,353,'Δx',18)
    s.line(790,150,790,280,COLORS['ink'])
    for y in [150,280]: s.line(784,y,796,y,COLORS['ink'])
    s.text(820,220,'Δt',18)
    s.text(470,520,'uᵢⁿ⁺¹ = uᵢⁿ − C (uᵢⁿ − uᵢ₋₁ⁿ)     C = c Δt / Δx',21)
    s.text(470,550,'Blue: known at n     Teal: unknown at n + 1     Arrows: dependencies',15)
    return s


def render_grid(history, step, node, courant):
    """Reveal a left-to-right sweep; future cells remain question marks."""
    s=Scene(1000,650, export_drawio=False)
    s.text(500,32,'FTBS  |  Interactive Time-Marching Process',23)
    # Separate SVG text elements: XML collapses repeated spaces in a single label.
    for x, label in [(150, f'C = {courant:.2f}'), (365, f'Time step: n = {step}'),
                     (625, f'Node: i = {node}'), (850, f't* = nC = {step*courant:.2f}')]:
        s.text(x, 63, label, 17)
    xs=np.linspace(250,850,history.shape[1]); ys=np.linspace(460,120,history.shape[0])
    s.line(210,495,910,495,COLORS['ink'],True,2)
    s.line(210,495,210,90,COLORS['ink'],True,2)
    s.text(955,500,'x / Δx',17); s.text(205,80,'n',18)
    for x in xs: s.line(x,100,x,480)
    for n,y in enumerate(ys):
        s.line(230,y,875,y)
        s.text(178,y+5,str(n),17)
    if step:
        for j in [node-1,node]:
            p=np.array([xs[j],ys[step-1]]); q=np.array([xs[node],ys[step]])
            direction=(q-p)/np.linalg.norm(q-p)
            a=p+direction*25; b=q-direction*27
            s.line(*a,*b,COLORS['known'],True,3)
    s.line(220,ys[step],235,ys[step],COLORS['current'],True,3)
    for n,y in enumerate(ys):
        for j,x in enumerate(xs):
            if j == 0: state = 'boundary'
            elif step and n == step and j == node: state = 'current'
            elif step and n == step - 1 and j in (node - 1, node): state = 'known'
            elif n < step or n == 0 or (n == step and j < node): state = 'done'
            else: state = 'future'
            label = '?' if state == 'future' else f'{history[n,j]:.5g}'
            s.node(x,y,label,state)
    for j,x in enumerate(xs): s.text(x,523,str(j))
    s.text(552,554,'Initial Condition: n = 0',17)
    for y, label in zip(range(261, 334, 24), ['Inflow', 'Boundary', 'Condition', 'u₀ⁿ = 1']):
        s.text(99, y, label, 16, COLORS['boundary'])
    for x,label,state in [(100,'Boundary','boundary'),(290,'Known','known'),(475,'Current','current'),(670,'Completed','done'),(875,'Not computed','future')]:
        s.node(x-60,596,'',state,9); s.text(x+10,601,label,14)
    s.text(500,634,'t* = ct/Δx; layer spacing denotes Δt. C = 0 gives zero time advance. Display values are rounded.',13)
    return s.svg()


def formula_text(history, step, node, courant):
    if step==0:
        return f'Initial Condition: u⁰ = {history[0].tolist()}. No update at n = 0.'
    a,b=history[step-1,node],history[step-1,node-1]
    return (f'u[{node}]^{step} = u[{node}]^{step-1} − C (u[{node}]^{step-1} − u[{node-1}]^{step-1})\n'
            f'= {a:.8g} − {courant:.4g} × ({a:.8g} − {b:.8g}) = {history[step,node]:.8g}')


def solution_figure(history, step, courant, show_exact=False):
    import matplotlib as mpl
    from matplotlib.figure import Figure
    ink_keys = ('text.color', 'axes.labelcolor', 'xtick.color', 'ytick.color', 'axes.edgecolor')
    with mpl.rc_context(dict.fromkeys(ink_keys, COLORS['ink']) | {'figure.facecolor': 'white', 'axes.facecolor': 'white'}):
        fig=Figure(figsize=(9.5,3.3),layout='constrained')
        ax=fig.subplots()
        x=np.arange(history.shape[1])
        ax.plot(x,history[0],'--',color='#87919E',label='Initial nodal values',linewidth=2)
        ax.plot(x,history[step],'-o',color=COLORS['current'],label=f'Numerical solution n={step}',linewidth=2)
        if show_exact:
            fine=np.linspace(0,6,1201)
            ax.plot(fine,exact_hat(fine,step*courant),':',color='#7158A5',label='Exact translated top hat',linewidth=2)
        ax.set(xlabel='x (dimensionless; Δx = 1)',ylabel='u',xlim=(0,6),ylim=(0.85,2.25),
               title=f'Complete numerical layer n={step}  |  t={step*courant:.2f}, c=1')
        ax.grid(alpha=.2); ax.legend(loc='upper right',fontsize=8,facecolor='white',labelcolor=COLORS['ink'])
    return fig


class FTBSWidget:
    """Controller: compute state, then independently render SVG/formula/plot."""
    def __init__(self):
        import ipywidgets as w
        self._resetting=False
        style={'description_width':'115px'}
        self.time=w.IntSlider(value=0,min=0,max=4,description='Time Step',style=style,continuous_update=False)
        self.node=w.Dropdown(options=[(f'i = {i}',i) for i in range(1,7)],value=3,description='Spatial Node',style=style)
        self.courant=w.FloatSlider(value=.5,min=0,max=1,step=.05,description='Courant Number',style=style,continuous_update=False)
        self.exact=w.Checkbox(value=False,description='Show exact solution',indent=False)
        self.previous, self.next, self.reset = [w.Button(description=label)
                                                for label in ('Previous step', 'Next step', 'Reset')]
        self.output=w.Output(layout=w.Layout(width='100%',overflow='auto'))
        self.view=w.VBox([w.HBox([self.time,self.node],layout=w.Layout(flex_flow='row wrap')),
                          w.HBox([self.courant,self.exact],layout=w.Layout(flex_flow='row wrap')),
                          w.HBox([self.previous,self.next,self.reset]),self.output])
        for control in [self.time,self.node,self.courant,self.exact]: control.observe(self.update,names='value')
        self.previous.on_click(lambda _: self._move(-1))
        self.next.on_click(lambda _: self._move(1))
        self.reset.on_click(self._reset)
        self.update()

    def _move(self,delta):
        self.time.value=max(0,min(4,self.time.value+delta))

    def _reset(self,_=None):
        self._resetting=True
        try:
            self.time.value=0; self.node.value=3; self.courant.value=.5; self.exact.value=False
        finally:
            self._resetting=False
        self.update()

    def update(self,_=None):
        if self._resetting: return
        from IPython.display import SVG, HTML, Image
        self.history=solve_ftbs(self.courant.value)
        n,i,c=self.time.value,self.node.value,self.courant.value
        self.previous.disabled=n==0; self.next.disabled=n==4
        self.svg=render_grid(self.history,n,i,c)
        self.formula=formula_text(self.history,n,i,c)
        fig=solution_figure(self.history,n,c,self.exact.value)
        data=BytesIO()
        fig.savefig(data, format='png', dpi=115, facecolor='white')
        # Explicit output messages also work reliably in callbacks without capture context.
        self.output.outputs=()
        formula = HTML('<div style="background:white;color:#24364B;padding:14px;font:16px monospace;white-space:pre-wrap">' + escape(self.formula) + '</div>')
        for item in (SVG(self.svg), formula, Image(data=data.getvalue())):
            self.output.append_display_data(item)

    def _ipython_display_(self):
        from IPython.display import display
        display(self.view)


def interactive_ftbs():
    """Return a notebook-displayable component with all callbacks connected."""
    return FTBSWidget()


if __name__=='__main__':
    folder=Path(__file__).parent/'figures'
    folder.mkdir(exist_ok=True)
    scene=stencil_scene()
    (folder/'FTBS_Stencil.svg').write_text(scene.svg(),encoding='utf-8')
    (folder/'FTBS_Stencil.drawio').write_text(scene.drawio(),encoding='utf-8')