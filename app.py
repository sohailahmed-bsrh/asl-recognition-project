"""Compatibility entry point for the webcam application."""
from pathlib import Path
import runpy

runpy.run_path(str(Path(__file__).resolve().parent / "application" / "app.py"), run_name="__main__")
