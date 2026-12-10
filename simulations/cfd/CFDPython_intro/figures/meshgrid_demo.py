"""Interactive NumPy meshgrid demonstration for Jupyter notebooks."""

import numpy as np
import matplotlib.pyplot as plt
import ipywidgets as widgets
from IPython.display import display


def show_meshgrid(x=None, y=None):
    """Display an interactive grid and its X/Y coordinate matrices.

    Defaults to x=[0, 1, 2, 3], y=[0, 1, 2].
    Uses NumPy's default Cartesian ('xy') indexing: X[j, i], Y[j, i].
    Best suited to small grids for readable matrix labels.
    """
    x = np.asarray([0, 1, 2, 3] if x is None else x)
    y = np.asarray([0, 1, 2] if y is None else y)
    if x.ndim != 1 or y.ndim != 1 or not x.size or not y.size:
        raise ValueError('x and y must be nonempty one-dimensional arrays.')
    if not np.issubdtype(x.dtype, np.number) or not np.issubdtype(y.dtype, np.number) or np.iscomplexobj(x) or np.iscomplexobj(y) or not np.isfinite(x).all() or not np.isfinite(y).all():
        raise ValueError('x and y must contain finite real numbers.')
    X, Y = np.meshgrid(x, y, indexing='xy')
    nx, ny = len(x), len(y)

    def fmt(a):
        return f'{a:.6g}'

    def draw(i, j):
        fig = plt.figure(figsize=(max(8, nx * 1.1 + 3), max(6, ny * 0.55 + 4)), layout='constrained')
        gs = fig.add_gridspec(2, 2, height_ratios=[1.6, 1])
        ax = fig.add_subplot(gs[0, :])
        ax.scatter(X, Y, color='steelblue', s=32, zorder=3)
        for xx, yy in zip(X.flat, Y.flat):
            ax.annotate(f'({fmt(xx)}, {fmt(yy)})', (xx, yy), xytext=(0, 8),
                        textcoords='offset points', ha='center', fontsize=9)
        xx, yy = X[j, i], Y[j, i]
        ax.scatter(xx, yy, color='crimson', s=100, zorder=5)
        ax.plot([min(x), xx, xx], [yy, yy, min(y)], '--', color='crimson', alpha=.65)
        ax.set(xticks=x, yticks=y, xlabel='x', ylabel='y', title='Physical grid')
        ax.margins(x=.16, y=.28)
        ax.set_aspect('equal', adjustable='box')
        ax.grid(True, linestyle='--', alpha=.25)
        for k, (name, matrix, color) in enumerate([('X', X, 'steelblue'), ('Y', Y, 'seagreen')]):
            a = fig.add_subplot(gs[1, k])
            a.axis('off')
            table = a.table(cellText=[[fmt(v) for v in row] for row in matrix],
                            rowLabels=[f'j={r}' for r in range(ny)],
                            colLabels=[f'i={c}' for c in range(nx)],
                            cellLoc='center', rowLoc='center', bbox=[.13, .04, .85, .83])
            table.auto_set_font_size(False)
            table.set_fontsize(11)
            for cell in table.get_celld().values():
                cell.set_edgecolor('#cbd5e1')
                cell.set_linewidth(.7)
                cell.set_facecolor('white')
                cell.get_text().set_color('#263238')
            selected = table[j + 1, i]
            selected.set_facecolor('#ffe4e6')
            selected.set_edgecolor('crimson')
            selected.set_linewidth(2)
            selected.get_text().set_color('crimson')
            selected.get_text().set_weight('bold')
            a.set_title(f'{name}[{j}, {i}] = {fmt(matrix[j, i])}', color=color, fontsize=12)
        fig.suptitle(f'Index [{j}, {i}]  |  Physical coordinate ({fmt(xx)}, {fmt(yy)})', fontsize=14)
        plt.show()
        plt.close(fig)

    si = widgets.IntSlider(value=min(2, nx-1), min=0, max=nx-1, description='Column i:', continuous_update=False)
    sj = widgets.IntSlider(value=min(1, ny-1), min=0, max=ny-1, description='Row j:', continuous_update=False)
    output = widgets.interactive_output(draw, {'i': si, 'j': sj})
    display(widgets.VBox([si, sj, output]))
