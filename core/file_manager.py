#====================================================================================================
#
#                                  PROCESS MANAGER
#  Date: 15-12-2026
#  Charge: Manage the files in the simulation
#
#====================================================================================================

from core.system_state import SystemState

# Class in charge of the mangament of the simulated file system
class FileManager:

    def __init__(
        self,
        simulation_state: SystemState
    ) -> None:

        self.simulation_state = simulation_state


    # get_all_files - Function in charge of getting a copy of all the current files on the system
    # Expect a reference of the model itself
    # Return a list of all current files
    def get_all_files(self) -> list[str]:

        return self.simulation_state.files.copy()

    # get_visible_files - Function in charge of getting a copy of the current visible files on the simulated system
    # Expect a reference of the model itself
    # Return a list of all visible files
    def get_visible_files(self) -> list[str]:

        return [
            file
            for file in self.simulation_state.files
            if file not in self.simulation_state.hidden_files
        ]

    # hide_file - Function in charge of hiding a file on the simulated file system
    # Expect the name of the file on a string and a reference to the model itself
    # Return a bool marking if the file has been correctly hidden
    def hide_file(self, file: str) -> bool:

        if file not in self.simulation_state.files:
            return False

        if file in self.simulation_state.hidden_files:
            return False

        self.simulation_state.hidden_files.append(file)

        self.simulation_state.update_rootkit_status()

        self.simulation_state.add_event(
            f"[SIM] Archivo ocultado: {file}"
        )

        return True
    
    # restore_file - Function in charge of restoring a file on the simulated file system
    # Expect the name of the file on a string and a reference to the model itself
    # Return a bool marking if the file has been correctly restored
    def restore_file(self, file: str) -> bool:

        if file not in self.simulation_state.hidden_files:
            return False

        self.simulation_state.hidden_files.remove(file)

        self.simulation_state.rootkit_active = bool(
            self.simulation_state.hidden_processes
            or self.simulation_state.hidden_files
            or self.simulation_state.persistence_enabled
        )

        self.simulation_state.add_event(
            f"[SIM] Archivo restaurado: {file}"
        )

        return True