from ..transfers.PickList import PickList
from ..containers.Well import TransferError
from ..tools import round_at, did_you_mean


class AssemblyPicklistGenerator:
    """Class to generate robot picklists to mix genetic parts for DNA assembly.

    (for TECAN EVO, Labcyte ECHO, etc.)

    Parameters
    ----------

    part_mol, part_l, part_g
      Amount of each DNA part that an assembly mix should contain (provide
      either one of these). Parameter ``part_mol`` indicates a amount of
      molecules in mol, e.g. 13e-12 to specify "13 pico-mol of each DNA part".

    complement_to

    buffer_volume

    volume_rounding

    minimal_dispense_volume
    """

    def __init__(
        self,
        part_mol=None,
        part_l=None,
        part_g=None,
        complement_to=None,
        buffer_volume=0,
        volume_rounding=None,
        minimal_dispense_volume=0,
    ):

        self.part_mol = part_mol
        self.part_l = part_l
        self.part_g = part_g
        self.buffer_volume = buffer_volume
        self.complement_to = complement_to
        self.volume_rounding = volume_rounding
        self.minimal_dispense_volume = minimal_dispense_volume

    def make_picklist(
        self,
        assembly_plan,
        source_wells,
        destination_wells,
        buffer_well=None,
        complement_well=None,
    ):
        pass

    @staticmethod
    def get_part_from_well(well):
        pass

    def get_part_molar_weight(self, part_data):
        """Returns the molar weight of the sequence in g/m.
        http://cels.uri.edu/gsc/cndna.html
        """
        pass

    def volume_from_well(self, well, parts_data):
        pass
