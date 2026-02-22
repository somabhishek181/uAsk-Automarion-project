# Lightweight script to verify imports in the project environment
import sys
from pathlib import Path
project_root = Path(__file__).resolve().parents[0]
if str(project_root) not in sys.path:
    sys.path.insert(0, str(project_root))

print('Using python:', sys.executable)
try:
    from utils import get_driver
    from pages import ChatPage
    print('Imports OK: get_driver, ChatPage')
except Exception as e:
    import traceback
    traceback.print_exc()
    raise SystemExit(1)

