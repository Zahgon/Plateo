from collections import OrderedDict
import pandas
from sequenticon import sequenticon_batch

from ..applications.reports import template_path, report_writer
from ..tools import human_seq_size, did_you_mean


class AssemblyPlan:
    def __init__(self, assemblies, parts_data=None):
        if isinstance(assemblies, (list, tuple)):
            assemblies = OrderedDict(assemblies)
        self.assemblies = assemblies
        self.parts_data = parts_data

    def all_parts_used(self):
        return sorted(
            set([part for assembly in self.assemblies.values() for part in assembly])
        )

    def parts_without_data(self):
        pass

    def assemblies_featuring(self, part):
        pass

    def assemblies_with_records(self):
        pass

    def get_part_data(self, part_name):
        if part_name not in self.parts_data:
            candidates = did_you_mean(part_name, self.parts_data)
            if len(candidates) == 0:
                suggestions = ""
            else:
                candidates = ", ".join(candidates)
                suggestions = "Did you mean one of those ? %s" % candidates
            raise ValueError("Unknown part %s. %s." % (part_name, suggestions))
        return self.parts_data[part_name]

    def rename_part(self, part_name, new_name):
        pass

    @staticmethod
    def from_spreadsheet(filepath=None, dataframe=None, sheet_name=0, header=None):
        pass

    def to_spreadsheet(self, path):
        pass

    def assemblies_per_part(self):
        result = {}
        for assembly, parts in self.assemblies.items():
            for part in parts:
                if part not in result:
                    result[part] = set()
                result[part].add(assembly)
        for part, assemblies in result.items():
            result[part] = sorted(assemblies)
        return result

    def write_report(self, target):
        all_parts_used = self.all_parts_used()
        assemblies_per_part = self.assemblies_per_part()
        sequenticon_dict = None
        parts_length_dict = None
        first_part_data = list(self.parts_data.values())[0]
        if "record" in first_part_data:
            sequenticons = sequenticon_batch(
                [self.get_part_data(p)["record"] for p in all_parts_used],
                output_format="html_image",
            )
            sequenticon_dict = OrderedDict(
                [(name, icon) for (name, icon) in sequenticons]
            )
        if ("record" in first_part_data) or ("size" in first_part_data):
            parts_length_dict = {
                part: human_seq_size(self.get_part_length(part))
                for part in all_parts_used
            }
        html = report_writer.pug_to_html(
            path=template_path("assembly_plan_report.pug"),
            assembly_plan=self,
            sequenticon_dict=sequenticon_dict,
            parts_length_dict=parts_length_dict,
            all_parts_used=all_parts_used,
            assemblies_per_part=assemblies_per_part,
        )
        report_writer.write_report(html, target)

    def get_part_length(self, part_name):
        data = self.get_part_data(part_name)
        if "size" in data:
            return data["size"]
        else:
            return len(data["record"])
