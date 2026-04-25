from ..containers import Plate96
import pandas


def plate_from_nanoquant_reads(
    nanoquant_files, plate_class=Plate96, direction="column"
):
    """Return a plate of DNA concentrations and qualities from NanoQuant reads.

    Parameters
    ----------

    nanoquant_files
      List of file paths or file-like objects, pointing each to a nanoquant
      read (which is a simple table of 16 concentration-quality pairs).

    plate_class
      The plateo container class of the plate to return, e.g. Plate96, or
      Plate384

    direction
      either row or column depending on which directions the wells of the
      original plates were sampled. But due to the shape of the nanoquant,
      it will certainly always be column.

    Returns
    -------

    A plate object where wells have attributes ``well.data.concentration``
    (in microg / microL) and a ``well.data.quality`` (log ratio 220 / 230).
    """
    pass
