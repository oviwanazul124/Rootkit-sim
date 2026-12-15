#====================================================================================================
#
#                                  persistence_manager
#  Date: 15-12-2026
#  Charge: Simulate reboot cycle 
#
#====================================================================================================

from core.system_state import SystemState

# Class in charge of simulation the reboot cycle of the simulated OS
class PersistenceManager:

    def __init__(
        self,
        simulation_state: SystemState
    ) -> None:

        self.simulation_state = simulation_state


    # enable_persistence - Function in charge in enabling the persistence
    # Expect only the reference model itself
    # Return a boolean confirming the persistence has been enabled
    def enable_persistence(self) -> bool:

        if self.simulation_state.persistence_enabled:
            return False

        self.simulation_state.persistence_enabled = True

        self.simulation_state.update_rootkit_status()

        self.simulation_state.add_event(
            "[SIM] Se ha activado la persistencia."
        )

        return True

    # disable_persistence - Function in charge in disabling the persistence
    # Expect only the reference model itself
    # Return a boleean confimirng the persisten has been disabled
    def disable_persistence(self) -> bool:

        if not self.simulation_state.persistence_enabled:
            return False

        self.simulation_state.persistence_enabled = False

        self.simulation_state.update_rootkit_status()

        self.simulation_state.add_event(
            "[SIM] Persistence disabled."
        )

        return True

    # simulate_reboot - Funciton in charge of simulating the reboot itself
    # Expect the reference to the model itself
    # Returns nothing
    def simulate_reboot(self) -> None:

        self.simulation_state.reboot_count += 1

        self.simulation_state.add_event(
            "[SIM] Reinicio solicitado."
        )

        if self.simulation_state.persistence_enabled:

            self.simulation_state.add_event(
                "[SIM] Se ha mantenido la información por la persistencia."
            )

        else:

            self.simulation_state.hidden_processes.clear()
            self.simulation_state.hidden_files.clear()

            self.simulation_state.add_event(
                "[SIM] Se ha eliminado la información temporal."
            )

        self.simulation_state.update_rootkit_status()

        self.simulation_state.add_event(
            "[SIM] Se ha completado el reinicio."
        )