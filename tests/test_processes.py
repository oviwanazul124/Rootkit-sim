#====================================================================================================
#
#                                  test processes
#  Date: 15-12-2026
#  Charge: Test the processes
#
#====================================================================================================

import pytest

from core.system_state import SystemState
from core.process_manager import ProcessManager

@pytest.fixture

def setup_manager():

    state = SystemState()
    manager = ProcessManager(state)
    return state, manager

def test_initial_processes(setup_manager):
    state, manager = setup_manager

    assert "demo.exe" in manager.get_all_processes()
    assert "demo.exe" in manager.get_visible_processes()
    assert state.rootkit_active is False

def test_simulated_concealment(setup_manager):
    state, manager = setup_manager

    manager.hide_process("demo.exe")

    assert "demo.exe" in manager.get_all_processes()
    assert "demo.exe" not in manager.get_visible_processes()
    assert state.rootkit_active is True

def test_restore_process(setup_manager):
    state, manager = setup_manager
    
    manager.hide_process("demo.exe")
    manager.restore_process("demo.exe")

    assert "demo.exe" in manager.get_visible_processes()
    assert state.rootkit_active is False

def test_event_log(setup_manager):
    state, manager = setup_manager

    initial_count = len(state.events)

    manager.hide_process("demo.exe")
    manager.restore_process("demo.exe")

    assert len(state.events) > initial_count
