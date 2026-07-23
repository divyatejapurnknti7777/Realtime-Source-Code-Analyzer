import os
from pathlib import Path
import logging


logging.basicConfig(level=logging.INFO, format='[%(asctime)s] : %(message)s:')

list_of_files=[
    "src/_init__.py",
    "src/helpers.py",
    "src/prompt.py",
    ".env",
    "setup.py",
    "app.py",
    "research/trails.ipynb",
    
]


for file_path in list_of_files:
    file_path = Path(file_path)
    filedir, filename = os.path.split(file_path)

    if filedir != "":
        os.makedirs(filedir, exist_ok=True)
        logging.info(f"Directory {filedir} created successfully")


    if not os.path.exists(file_path):
        with open(file_path, "w") as f:
            pass
        logging.info(f"File {file_path} created successf/ully in {filedir}")
    else:
        logging.info(f"File {file_path} already exists in {filedir}")