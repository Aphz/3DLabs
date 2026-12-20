# Usa el hueco del "prefijo de máquina" de Cura para poner el material: TPU_pieza.gcode
import re
from UM.Extension import Extension
from UM.Logger import Logger
from cura.CuraApplication import CuraApplication


def prefijo_de(material_type):
    """'TPU 95A' -> 'TPU', 'PETG' -> 'PETG', 'PLA+' -> 'PLA+'"""
    t = (material_type or "").strip().upper().split(" ")[0]
    return re.sub(r"[^A-Z0-9+]", "", t)


assert prefijo_de("TPU 95A") == "TPU" and prefijo_de("petg") == "PETG" and prefijo_de("PLA+") == "PLA+" and prefijo_de(None) == ""


class PrefijoMaterial(Extension):
    def __init__(self):
        super().__init__()
        self._app = CuraApplication.getInstance()
        self._app.engineCreatedSignal.connect(self._enganchar)

    def _enganchar(self):
        info = self._app.getPrintInformation()
        app = self._app

        def definir_prefijo():
            stack = app.getGlobalContainerStack()
            tipo = ""
            if stack and stack.extruderList:
                tipo = stack.extruderList[0].material.getMetaDataEntry("material", "")
            info._abbr_machine = prefijo_de(tipo)
            Logger.log("d", "PrefijoMaterial: material '%s' -> prefijo '%s'", tipo, info._abbr_machine)

        info._defineAbbreviatedMachineName = definir_prefijo
        app.getPreferences().setValue("cura/jobname_prefix", True)
        app.getMachineManager().activeMaterialChanged.connect(info._updateJobName)
        info.jobNameChanged.connect(lambda: Logger.log("i", "PrefijoMaterial: nombre de trabajo '%s'", info.jobName))
        info._updateJobName()
        Logger.log("i", "PrefijoMaterial activo: prefijo '%s'", info._abbr_machine)
