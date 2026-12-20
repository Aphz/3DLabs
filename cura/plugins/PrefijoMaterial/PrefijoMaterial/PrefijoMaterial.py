# Nombre del trabajo = MATERIAL_pieza[_xN]: usa el hueco del "prefijo de máquina" de Cura
# para el material y agrega la cantidad de piezas en la cama cuando hay más de una.
import re
from UM.Extension import Extension
from UM.Logger import Logger
from cura.CuraApplication import CuraApplication


def prefijo_de(material_type):
    """'TPU 95A' -> 'TPU', 'PETG' -> 'PETG', 'PLA+' -> 'PLA+'"""
    t = (material_type or "").strip().upper().split(" ")[0]
    return re.sub(r"[^A-Z0-9+]", "", t)


def con_cantidad(nombre, n):
    """Quita un _xN anterior y agrega el nuevo solo si hay más de una pieza."""
    base = re.sub(r"_x\d+$", "", nombre)
    return base + (f"_x{n}" if n > 1 else "")


assert prefijo_de("TPU 95A") == "TPU" and prefijo_de("petg") == "PETG" and prefijo_de("PLA+") == "PLA+" and prefijo_de(None) == ""
assert con_cantidad("TPU_tope", 1) == "TPU_tope" and con_cantidad("TPU_tope", 4) == "TPU_tope_x4" and con_cantidad("TPU_tope_x4", 2) == "TPU_tope_x2"


class PrefijoMaterial(Extension):
    def __init__(self):
        super().__init__()
        self._app = CuraApplication.getInstance()
        self._app.engineCreatedSignal.connect(self._enganchar)

    def _enganchar(self):
        app = self._app
        info = app.getPrintInformation()
        escena = app.getController().getScene()

        def definir_prefijo():
            stack = app.getGlobalContainerStack()
            tipo = ""
            if stack and stack.extruderList:
                tipo = stack.extruderList[0].material.getMetaDataEntry("material", "")
            info._abbr_machine = prefijo_de(tipo)

        def piezas():
            # objetos de primer nivel que se imprimen (un grupo cuenta como una pieza)
            return sum(1 for n in escena.getRoot().getChildren()
                       if n.callDecoration("isSliceable") or n.callDecoration("isGroup"))

        original = info._updateJobName
        ultimo = [""]

        def actualizar_nombre():
            original()
            if info._is_user_specified_job_name or info._job_name == info.UNTITLED_JOB_NAME:
                return
            nuevo = con_cantidad(info._job_name, piezas())
            if nuevo != info._job_name:
                info._job_name = nuevo
                info.jobNameChanged.emit()
            if info._job_name != ultimo[0]:
                ultimo[0] = info._job_name
                Logger.log("i", "PrefijoMaterial: nombre '%s'", info._job_name)

        info._defineAbbreviatedMachineName = definir_prefijo
        info._updateJobName = actualizar_nombre
        app.getPreferences().setValue("cura/jobname_prefix", True)
        app.getMachineManager().activeMaterialChanged.connect(actualizar_nombre)
        # UM.Signal guarda funciones con referencia débil: hay que retenerlas en self
        self._actualizar = actualizar_nombre
        self._al_cambiar_escena = lambda *_: actualizar_nombre()
        escena.sceneChanged.connect(self._al_cambiar_escena)
        actualizar_nombre()
        Logger.log("i", "PrefijoMaterial activo")
