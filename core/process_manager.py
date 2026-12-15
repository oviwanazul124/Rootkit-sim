#====================================================================================================
#
#                                  PROCESS MANAGER
#  Date: 15-12-2026
#  Charge: Manage the process in the simulation
#
#====================================================================================================

from core.system_state import SystemState

class ProcessManager:

    def __init__(
            self,
            simulation_state: SystemState
    ) -> None:

        self.simulation_state = simulation_state

    def get_all_processes(self) -> list[str]:

        return self.simulation_state.processes.copy()

    def get_visible_processes(self) -> list[str]:

        return [
            process
            for process in self.simulation_state.processes
            if process not in
            self.simulation_state.hidden_processes
        ]

    def hide_process(self, process: str) -> bool:

        if process not in self.simulation_state.processes:
            return False

        if process in self.simulation_state.hidden_processes:
            return False

        self.simulation_state.hidden_processes.append(process)

        self.simulation_state.rootkit_active = True

        self.simulation_state.add_event(
            f"[SIM] Proceso ocultado: {process}"
        )

        return True

    def restore_process(self, process: str) -> bool:
        if process not in self.simulation_state.hidden_processes:
            return False

        self.simulation_state.hidden_processes.remove(process)

        self.simulation_state.rootkit_active = bool(
            self.simulation_state.hidden_processes
            or self.simulation_state.hidden_files
            or self.simulation_state.persistence_enabled
        )

        self.simulation_state.add_event(
            f"[SIM] Process restored: {process}"
        )

        return True