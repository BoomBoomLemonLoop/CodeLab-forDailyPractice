"""Interactive analytical demonstration of 2D linear convection in Jupyter."""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from IPython.display import display


def make_plot(t, cx, cy):
    """Draw a square translating with constant velocity (cx, cy)."""
    x0, y0, L = 1.0, 1.0, 2.0
    x, y = x0 + cx * t, y0 + cy * t
    with plt.style.context('dark_background'):
        fig, ax = plt.subplots(figsize=(5.5, 5.2))
        fig.patch.set_facecolor('#303640')
        ax.set_facecolor('#303640')
        ax.add_patch(Rectangle((x0, y0), L, L, edgecolor='gray',
                               facecolor='none', linestyle='--', linewidth=1.5,
                               label='Initial position'))
        ax.add_patch(Rectangle((x, y), L, L, edgecolor='limegreen',
                               facecolor='limegreen', alpha=0.25, linewidth=1.5,
                               label='Current position'))
        # Arrow represents velocity, drawn at a scale of 1 m per m/s.
        if cx != 0 or cy != 0:
            ax.quiver(x + L / 2, y + L / 2, cx, cy,
                      angles='xy', scale_units='xy', scale=1,
                      color='limegreen', width=0.009, zorder=5)
        ax.set(xlim=(0, 10), ylim=(0, 10), xlabel='x (m)', ylabel='y (m)',
               title='2D Linear Convection — Analytical Solution')
        ax.set_aspect('equal')
        ax.set_xticks(np.arange(0, 11))
        ax.set_yticks(np.arange(0, 11))
        ax.grid(alpha=0.18)
        ax.set_axisbelow(True)
        ax.legend(loc='upper left', fontsize=9)
        fig.tight_layout()
    return fig


def show_convection():
    """Display interactive time and velocity controls in a notebook."""
    import ipywidgets as widgets

    def slider(value, maximum, description):
        return widgets.FloatSlider(value=value, min=0, max=maximum, step=0.1,
                                   description=description,
                                   style={'description_width': '110px'},
                                   layout=widgets.Layout(width='95%'),
                                   continuous_update=True)

    t_slider = slider(0.7, 3, 'Time (s)')
    cx_slider = slider(0.9, 2, 'cx (m/s)')
    cy_slider = slider(0.9, 2, 'cy (m/s)')
    info = widgets.HTML()

    def update(t, cx, cy):
        # Disable automatic figure display to avoid duplicate plots.
        with plt.ioff():
            fig = make_plot(t, cx, cy)
            display(fig)
            plt.close(fig)
        speed = np.hypot(cx, cy)
        theta = (f'{np.degrees(np.arctan2(cy, cx)):.1f}°'
                 if speed else 'Undefined')
        info.value = (
            f'<b>x displacement:</b> {cx*t:.2f} m &nbsp; '
            f'<b>y displacement:</b> {cy*t:.2f} m<br>'
            f'<b>Speed:</b> {speed:.3f} m/s &nbsp; '
            f'<b>Direction:</b> {theta}')

    output = widgets.interactive_output(update, {
        't': t_slider, 'cx': cx_slider, 'cy': cy_slider})
    reset = widgets.Button(description='Reset')

    def reset_values(_):
        t_slider.value, cx_slider.value, cy_slider.value = 0.7, 0.9, 0.9

    reset.on_click(reset_values)
    display(widgets.VBox([output, t_slider, cx_slider, cy_slider, info, reset]))


if __name__ == '__main__':
    show_convection()
