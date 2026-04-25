import textwrap

import numpy as np

try:
    import matplotlib.pyplot as plt
    import matplotlib.patches as patches
    from mpl_toolkits.axes_grid1.inset_locator import inset_axes

    MATPLOTLIB_AVAILABLE = True
except ImportError:
    MATPLOTLIB_AVAILABLE = False
from tqdm import tqdm

from ..containers.helper_functions import compute_rows_columns, number_to_rowname

letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def draw_plate_layout(num_wells, ax):
    """Draw the plate's border, row letters, column numbers."""
    pass


def place_inset_ax_in_data_coordinates(ax, bbox):
    """Return an ax inset in the given ax at the given bbox in
    data coordinates (bottom, left, width, height)"""
    pass


class PlatePlotter:
    """Base class for all matplotlib-based plate plotters"""

    def plot_plate(
        self, plate, ax=None, well_filter=None, progress_bar=False, figsize=(10, 5)
    ):
        """Plot the plate using Matplotlib.

        Parameters
        ----------

        plate
          The plate object to be plotted.

        ax
          The Matplotlib ax on which to plot. If none is provided, one will
          be created (and returned at the end)

        well_filter
          Function f(well)=>true/false. Wells returning false will not be
          considered.

        progress_bar
          If true, display a progress bar while plotting.

        figsize
          Size of the figure, width/height in inches.


        Returns
        -------

        ax, stats
          The matplotlib ax on which the figure was plotted, and the computed
          stats in format {wellname: well_stat}, (if relevant)
        """
        pass

    def post_process(self, ax, stats):
        pass


class PlateColorsPlotter(PlatePlotter):
    """Plot a plate's well statistic with wells colored differently.

    Parameters
    ----------

    stat_function
      The function to be plotted, with signature (well) => value

    with_colorbar
      It true a colorbar giving a scale for color values will be plotted
      alongside the map

    """

    def __init__(
        self,
        stat_function,
        colormap=None,
        plot_colorbar=False,
        well_radius="full",
        vmin=None,
        vmax=None,
        alpha=1.0,
        edge_width=1,
    ):
        self.stat_function = stat_function
        self.colormap = colormap
        self.plot_colorbar = plot_colorbar
        self.well_radius = well_radius
        self.alpha = alpha
        self.vmin = vmin
        self.vmax = vmax
        self.edge_width = edge_width

    def plot_well(self, ax, x, y, well):
        pass

    def post_process(self, ax, stats):
        pass


class PlateTextPlotter(PlatePlotter):
    """Plot a plate's well statistic as text at the well's positions.

    Parameters
    ----------

    text_function
      A function (well) => text

    with_colorbar
      It true a colorbar giving a scale for color values will be plotted
      alongside the map
    """

    def __init__(self, text_function, line_length=None, fontdict=None):

        self.fontdict = {} if fontdict is None else fontdict
        self.text_function = text_function
        self.line_length = line_length

    def plot_well(self, ax, x, y, well):
        pass


class PlateGraphsPlotter(PlatePlotter):
    """Plot a graph (for instance time series) for each well of the plate

    The result has the shape of a plate, with each well replaced by a graph.

    Parameters
    ----------

     plot_function
       A function f(well, well_ax) which plots something on the provided
       ``well_ax`` depending on the ``well``.

     subplot_size
       (width, height) of subplots, between 0 and 1 (1 meaning the graphs of
       the different wells will have virtually no margin between them)

    """

    def __init__(self, plot_function, subplot_size=(0.7, 0.7)):

        self.plot_function = plot_function
        self.subplot_size = subplot_size
        self.subplot_width = float(subplot_size[0])
        self.subplot_height = float(subplot_size[1])

    def plot_well(self, ax, x, y, well):
        pass
