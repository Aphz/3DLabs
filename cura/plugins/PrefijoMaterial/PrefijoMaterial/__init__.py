from . import PrefijoMaterial

def getMetaData():
    return {}

def register(app):
    return {"extension": PrefijoMaterial.PrefijoMaterial()}
