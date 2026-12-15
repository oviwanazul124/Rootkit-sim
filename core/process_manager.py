#====================================================================================================
#
#                                  PROCESS MANAGER
#  Date: 15-12-2026
#  Charge: Manage the process in the simulation
#
#====================================================================================================

from core.system_state import SystemState

# Class in charge of managing the processes int he simulated state
class ProcessManager:

    def __init__(
            self,
            simulation_state: SystemState
    ) -> None:

        self.simulation_state = simulation_state

    # get_all_processes - Function that returns a copy of all the process current running
    # Expect only the reference of the model itself
    # Returns a list of string with the processes
    def get_all_processes(self) -> list[str]:

        return self.simulation_state.processes.copy()
    
    # get_visible_processes - Function that returns a copy of all visible process current running
    # Expect only the reference of the model itself
    # Returns a list of string with the processes visible at the moment
    def get_visible_processes(self) -> list[str]:

        return [
            process
            for process in self.simulation_state.processes
            if process not in
            self.simulation_state.hidden_processes
        ]

    # hide_process - Function that hides a process that is being showed
    # Expect the refente of the model itself and also the name of the process to hide
    # Return a bool indicating if the processed was correct or not
    def hide_process(self, process: str) -> bool:

        if process not in self.simulation_state.processes:
            return False

        if process in self.simulation_state.hidden_processes:
            return False

        self.simulation_state.hidden_processes.append(process)

        self.simulation_state.update_rootkit_status()

        self.simulation_state.add_event(
            f"[SIM] Proceso ocultado: {process}"
        )

        return True

    # restore_process - Function that restores the visibility of a process
    # Expect the reference of the model istself and the name of the process 
    # Return a bool indicating if the process was correct or not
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