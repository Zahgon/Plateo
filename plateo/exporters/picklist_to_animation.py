"""Module to produce animations of the picklist (one image per transfer).


**Organization:**

.. mermaid::

    graph TD
    pt[plot_transfer]
    lsatp[list_source_and_target_plates]
    mtf[make_transfer_figure]
    a[animate]
    wpdf[write_pdf]
    mf[message_function]
    mplftnpim[mplfig_to_npimage]
    pp[plot_plates]

    lsatp --> pp
    pp --> pt
    pt -->mtf
    mf --> mtf
    mtf --> wpdf
    mplftnpim --> a
    mtf --> a
"""

from matplotlib.patches import ConnectionPatch
from proglog import ProgressBarLogger, TqdmProgressBarLogger
from matplotlib.backends.backend_agg import FigureCanvasAgg
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.backends.backend_pdf import PdfPages
import imageio


class PicklistAnimator:
    """A picklist animator !

    Parameters
    ----------
    plate_plotters
      A dictionnary ``{plate_name: plotter_to_use_for_that_plate}``
      Where the plotter is a Plateo PlatePlotter.

    message_function
      A function ``(picklist, transfer) => string`` taking as input a Plateo
      Picklist and Transfer objects.

    logger
      Either None for no logger, 'bar' for a progress bar logger, or any custom
      Proglog progress bar logger.


    Examples
    --------
    >>> animator = PicklistAnimator(
    >>>     plate_plotters={
    >>>         'Source_1': success_plotter,
    >>>         'Source_2': success_plotter,
    >>>         'Target': volume_plotter
    >>>     },
    >>>     logger=TqdmProgressBarLogger(bars=['transfers'])
    >>> )
    >>> animator.animate(picklist, "test.mp4", fps=3)


    """

    def __init__(
        self,
        plate_plotters,
        message_function=None,
        plate_figure_size=(8, 6),
        logger="bar",
    ):
        """Initialize."""
        self.plate_plotters = plate_plotters
        if logger is None:
            logger = ProgressBarLogger()
        elif logger == "bar":
            logger = TqdmProgressBarLogger(bars=["transfers"])
        self.logger = logger
        self.message_function = message_function
        self.plate_figure_size = plate_figure_size

    @staticmethod
    def mplfig_to_npimage(fig):
        """Converts a matplotlib figure to a RGB array"""
        pass

    @staticmethod
    def list_source_and_target_plates(picklist):
        """Return two lists: plates with resp. source wells and target wells.

        In the final animation, source plates will be on the left and target
        plates on the right.
        """
        pass

    def plot_plates(self, source_plates, target_plates, axes=None):
        """Plot all plates, sources on the left, targets on the right.

        Parameters
        ----------

        source_plates
          List of plates with (at least mostly) source wells.

        target_plates
          List of plates with (at least mostly) destination wells.

        axes
          (left, right): Two lists of matplotlib axes, one for the source
          plates on the left, one for the destination plates on the right.

        """
        pass

    def plot_transfer(self, transfer, source_plates, target_plates, axes=None):
        """Plot the plates and add and arrow for the transfer"""
        pass

    def _make_transfer_figure(self, picklist, transfer=None, axes=None):
        pass

    def animate(self, picklist, target, dpi=160, fps=5):
        """Create a movie of the picklist.

        Parameters
        ----------
        picklist
          Picklist to be animated

        target
          File path or file-like object where to write the movie.

        dpi
          Resolution of the image. The larger the dpi, the larger the image.

        fps
          Frames per second
        """
        pass

    def write_pdf(self, picklist, target):
        """Create a multi-page PDF animation of the picklist.

        Parameters
        ----------


        """
        pass
