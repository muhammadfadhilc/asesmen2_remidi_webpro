import os
import runpy
import sys
import tempfile


WORKSPACE = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
TMP_DIR = os.path.join(WORKSPACE, "tmp_render")
RENDERER = r"C:\Users\rrelb\.codex\plugins\cache\openai-primary-runtime\documents\26.601.10930\skills\documents\render_docx.py"

os.makedirs(TMP_DIR, exist_ok=True)
os.environ["TEMP"] = TMP_DIR
os.environ["TMP"] = TMP_DIR
os.environ["TMPDIR"] = TMP_DIR
tempfile.tempdir = TMP_DIR

sys.argv = [RENDERER] + sys.argv[1:]
runpy.run_path(RENDERER, run_name="__main__")
