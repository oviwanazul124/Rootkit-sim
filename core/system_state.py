#====================================================================================================
#
#                                  SYSTEM STATE
#  Date: 15-12-2026
#  Charge: This file contain the model of the simulated system state with his processes and files  
#
#====================================================================================================

from datetime import datetime

# Class in charge of simulating a system state for the Rootkit simulation
class SystemState:

    def __init__(self) -> None:
        self.reset()

    # reset - Function in charge of setting up / resseting the system to a initial state
    # Prepares a set of data of a simulated operative system
    # Dosent return anything
    def reset(self) -> None:

        # Set of processes of the simulated system
        self.processes = [
            "system.exe",
            "explorer.exe",
            "browser.exe",
            "editor.exe",
            "demo.exe"
        ]

        # Set of files for the simulated system
        self.files = [
            "document.txt",
            "config.txt",
            "system.log",
            "demo.txt"
        ]

        # Set of hidden processes when resetting is on 0
        self.hidden_processes = []

        # Set of hidden files when resseting is on 0
        self.hidden_files = []

        # Set for orientated events ocurring on the system itself
        self.events = []

        self.rootkit_active = False

        # Flag in charge to detect if the persistence of the rootkit is active, or not
        self.persistence_enabled = False

        # Counter of the number of reboots the simulated system has had.
        self.reboot_count = 0


    # add_event - Function for adding events to the simulated system
    # Takes two parameters the definition of the model itself and a string for the event
    # Returns nothing
    def add_event(self, message : str) -> None:
        timestamp = datetime.now().strftime("%H:%M:%S")

        self.events.append(
            f"[{timestamp}] {message}"
        )

    # update_rootkit_status - Function in charge of updating the current status of the rootkit
    # Expect the reference of the model itself
    # Returns nothing
    def update_rootkit_status(self) -> None:
    
        self.rootkit_active = bool(
        self.hidden_processes
        or self.hidden_files
        or self.persistence_enabled
        )