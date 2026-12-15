#====================================================================================================
#
#                                  test persistence
#  Date: 15-12-2026
#  Charge: Test the processes
#
#====================================================================================================

import pytest

from core.system_state import SystemState
from core.process_manager import ProcessManager
from core.file_manager import FileManager
from core.persistence_manager import PersistenceManager


@pytest.fixture
def simulation_state():
    return SystemState()


@pytest.fixture
def manager(simulation_state):
    return PersistenceManager(simulation_state)


def test_initial_state(simulation_state):

    assert simulation_state.persistence_enabled is False
    assert simulation_state.reboot_count == 0


def test_enable_persistence(manager, simulation_state):

    assert manager.enable_persistence() is True
    assert simulation_state.persistence_enabled is True


def test_disable_persistence(manager, simulation_state):

    manager.enable_persistence()

    assert manager.disable_persistence() is True
    assert simulation_state.persistence_enabled is False


def test_duplicate_enable(manager):

    assert manager.enable_persistence() is True
    assert manager.enable_persistence() is False


def test_duplicate_disable(manager):

    assert manager.disable_persistence() is False


def test_reboot_counter(manager, simulation_state):

    manager.simulate_reboot()
    manager.simulate_reboot()

    assert simulation_state.reboot_count == 2


def test_reboot_without_persistence(
    manager,
    simulation_state
):

    processes = ProcessManager(simulation_state)
    files = FileManager(simulation_state)

    processes.hide_process("demo.exe")
    files.hide_file("demo.txt")

    manager.simulate_reboot()

    assert simulation_state.hidden_processes == []
    assert simulation_state.hidden_files == []
    assert simulation_state.rootkit_active is False


def test_reboot_with_persistence(
    manager,
    simulation_state
):

    processes = ProcessManager(simulation_state)
    files = FileManager(simulation_state)

    processes.hide_process("demo.exe")
    files.hide_file("demo.txt")

    manager.enable_persistence()
    manager.simulate_reboot()

    assert "demo.exe" in simulation_state.hidden_processes
    assert "demo.txt" in simulation_state.hidden_files
    assert simulation_state.rootkit_active is True


def test_disable_and_reboot(
    manager,
    simulation_state
):

    manager.enable_persistence()
    manager.disable_persistence()
    manager.simulate_reboot()

    assert simulation_state.rootkit_active is False


def test_event_history_preserved(
    manager,
    simulation_state
):

    simulation_state.add_event("Evento previo")

    manager.simulate_reboot()

    assert any(
        "Evento previo" in event
        for event in simulation_state.events
    )


def test_reset(manager, simulation_state):

    manager.enable_persistence()
    manager.simulate_reboot()

    simulation_state.reset()

    assert simulation_state.persistence_enabled is False
    assert simulation_state.rootkit_active is False
    assert simulation_state.reboot_count == 0