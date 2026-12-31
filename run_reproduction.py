"""Quick numerical inventory check and regenerate the five manuscript figures."""
from pathlib import Path
import subprocess,sys
R=Path(__file__).resolve().parent
for script in ['code/audit_recovered_panel.py','code/reproduce_summary.py','code/build_figures.py']:
    subprocess.run([sys.executable,str(R/script)],cwd=R,check=True)
