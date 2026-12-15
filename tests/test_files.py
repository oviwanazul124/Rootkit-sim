#====================================================================================================
#
#                                  test files
#  Date: 15-12-2026
#  Charge: Test the files
#
#====================================================================================================

import pytest

from core.system_state import SystemState
from core.file_manager import FileManager
from core.process_manager import ProcessManager


@pytest.fixture
def simulation_state():
    return SystemState()


@pytest.fixture
def file_manager(simulation_state):
    return FileManager(simulation_state)


def test_initial_files(file_manager):

    assert len(file_manager.get_all_files()) == 4
    assert len(file_manager.get_visible_files()) == 4


def test_hide_file(file_manager):

    assert file_manager.hide_file("demo.txt") is True
    assert "demo.txt" not in file_manager.get_visible_files()
    assert "demo.txt" in file_manager.get_all_files()


def test_restore_file(file_manager):

    file_manager.hide_file("demo.txt")

    assert file_manager.restore_file("demo.txt") is True
    assert "demo.txt" in file_manager.get_visible_files()


def test_duplicate_concealment(file_manager):

    assert file_manager.hide_file("demo.txt") is True
    assert file_manager.hide_file("demo.txt") is False


def test_invalid_file(file_manager):

    assert file_manager.hide_file("invalid.txt") is False


def test_restore_visible_file(file_manager):

    assert file_manager.restore_file("demo.txt") is False


def test_rootkit_status(file_manager, simulation_state):

    file_manager.hide_file("demo.txt")

    assert simulation_state.rootkit_active is True

    file_manager.restore_file("demo.txt")

    assert simulation_state.rootkit_active is False


def test_event_log(file_manager, simulation_state):

    file_manager.hide_file("demo.txt")

    assert any(
        "Archivo ocultado: demo.txt" in event
        for event in simulation_state.events
    )


def test_reset(file_manager, simulation_state):

    file_manager.hide_file("demo.txt")

    simulation_state.reset()

    assert simulation_state.hidden_files == []
    assert simulation_state.rootkit_active is False
    assert len(file_manager.get_visible_files()) == 4


def test_process_and_file_integration(
    file_manager,
    simulation_state
):

    process_manager = ProcessManager(simulation_state)

    process_manager.hide_process("demo.exe")
    file_manager.hide_file("demo.txt")

    assert simulation_state.rootkit_active is True

    file_manager.restore_file("demo.txt")

    # A fictional process is still hidden.
    assert simulation_state.rootkit_active is True

    process_manager.restore_process("demo.exe")

    assert simulation_state.rootkit_active is False