import sys
from pathlib import Path
import numpy as np
import pandas as pd
import sklearn
import matplotlib

print("Python:", sys.version)
print("NumPy:", np.__version__)
print("Pandas:", pd.__version__)
print("Scikit-learn:", sklearn.__version__)
print("Matplotlib:", matplotlib.__version__)
print("Current directory:", Path.cwd())
print("SMOKE TEST OK")
