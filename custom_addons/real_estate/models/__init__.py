import os
import importlib

models_dir = os.path.dirname(__file__)

for file in os.listdir(models_dir):
    if file.endswith(".py") and file != "__init__.py":
        module_name = file[:-3]
        importlib.import_module(f".{module_name}", package=__name__)
