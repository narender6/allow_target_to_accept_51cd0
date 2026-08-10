import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))
import allow_target_to_accept_51cd0 as mod

def test_cli_runs():
    assert mod.cli([]) in (0, 1)
