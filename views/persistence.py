#====================================================================================================
#
#                                  persistence view
#  Date: 15-12-2026
#  Charge: Handle the view of the persistence options
#
#====================================================================================================

import customtkinter as ctk

from core.system_state import SystemState
from core.persistence_manager import PersistenceManager

# Class in charge of managing the view of the persistence itself
class PersistenceView(ctk.CTkFrame):

    def __init__(
        self,
        parent,
        simulation_state: SystemState
    ) -> None:

        super().__init__(parent, fg_color="transparent")

        self.simulation_state = simulation_state

        self.manager = PersistenceManager(
            simulation_state
        )

        self.grid_columnconfigure((0, 1), weight=1)
        self.grid_rowconfigure(5, weight=1)

        self.create_widgets()
        self.refresh()

    # create_widgets - Function in charge of creating the widges of the persistence view
    # Expect only the reference to the model itself
    # Returns nothing
    def create_widgets(self) -> None:

        # Header
        ctk.CTkLabel(
            self,
            text="Persistencia del sistema",
            font=("Arial", 30, "bold")
        ).grid(
            row=0, column=0,
            columnspan=2,
            sticky="w",
            padx=20, pady=20
        )

        # Status cards
        self.persistence_label = self.create_card(
            "Persistencia", 1, 0
        )

        self.rootkit_label = self.create_card(
            "Estado del rootkit", 1, 1
        )

        self.reboot_label = self.create_card(
            "Reinicios simulados", 2, 0
        )

        self.hidden_label = self.create_card(
            "Objetos ocultos", 2, 1
        )

        # Control panel
        controls = ctk.CTkFrame(
            self,
            fg_color="#1A2130"
        )

        controls.grid(
            row=3, column=0,
            columnspan=2,
            sticky="ew",
            padx=10, pady=10
        )

        controls.grid_columnconfigure((0, 1), weight=1)

        self.enable_button = ctk.CTkButton(
            controls,
            text="Activar persistencia",
            fg_color="#991B1B",
            hover_color="#7F1D1D",
            command=self.enable_persistence
        )

        self.enable_button.grid(
            row=0, column=0,
            sticky="ew",
            padx=10, pady=10
        )

        self.disable_button = ctk.CTkButton(
            controls,
            text="Desabilitar la persistencia",
            command=self.disable_persistence
        )

        self.disable_button.grid(
            row=0, column=1,
            sticky="ew",
            padx=10, pady=10
        )

        # Simulated reboot button
        ctk.CTkButton(
            controls,
            text="Iniciar reinicio simulado",
            height=45,
            command=self.reboot_system
        ).grid(
            row=1, column=0,
            columnspan=2,
            sticky="ew",
            padx=10, pady=10
        )

        # Event log header
        ctk.CTkLabel(
            self,
            text="Registro de arranque",
            font=("Arial", 18, "bold")
        ).grid(
            row=4, column=0,
            columnspan=2,
            sticky="w",
            padx=20, pady=10
        )

        # Event log
        self.event_log = ctk.CTkTextbox(
            self,
            fg_color="#0B1019",
            text_color="#4ADE80",
            font=("Consolas", 13)
        )

        self.event_log.grid(
            row=5, column=0,
            columnspan=2,
            sticky="nsew",
            padx=10, pady=10
        )

    # create_card - Function in charge of creating the cards in the persistence view
    # Expected the reference to the model itself, a string that is the title, two int referencing the row and column
    # and at last the color
    # Returns a reference to a ctk.CTkLabel
    def create_card(
        self,
        title: str,
        row: int,
        column: int
    ) -> ctk.CTkLabel:

        card = ctk.CTkFrame(
            self,
            fg_color="#1A2130",
            corner_radius=12
        )

        card.grid(
            row=row,
            column=column,
            sticky="nsew",
            padx=10, pady=10
        )

        ctk.CTkLabel(
            card,
            text=title,
            text_color="#94A3B8",
            font=("Arial", 14)
        ).pack(
            anchor="w",
            padx=20,
            pady=(15, 0)
        )

        value = ctk.CTkLabel(
            card,
            text="",
            text_color="#60A5FA",
            font=("Arial", 28, "bold")
        )

        value.pack(
            anchor="w",
            padx=20,
            pady=(0, 15)
        )

        return value

    # refresh - Function in charge of refreshing the information on the persistence view
    # Expect the reference of the own model
    # Returns nothing
    def refresh(self) -> None:

        persistent = (
            self.simulation_state.persistence_enabled
        )

        active = self.simulation_state.rootkit_active

        hidden = (
            len(self.simulation_state.hidden_processes)
            + len(self.simulation_state.hidden_files)
        )

        self.persistence_label.configure(
            text="Activado" if persistent else "Desactivado",
            text_color="#FBBF24" if persistent else "#4ADE80"
        )

        self.rootkit_label.configure(
            text="Activado" if active else "Desactivado",
            text_color="#EF4444" if active else "#4ADE80"
        )

        self.reboot_label.configure(
            text=str(self.simulation_state.reboot_count)
        )

        self.hidden_label.configure(
            text=str(hidden)
        )

        # Update button availability
        self.enable_button.configure(
            state="disabled" if persistent else "normal"
        )

        self.disable_button.configure(
            state="normal" if persistent else "disabled"
        )

        # Update event log
        self.event_log.configure(state="normal")
        self.event_log.delete("1.0", "end")

        for event in self.simulation_state.events:

            self.event_log.insert(
                "end", event + "\n"
            )

        self.event_log.see("end")
        self.event_log.configure(state="disabled")

    # enable_persistence - Function in charge of activating the persistence
    # Expect the reference of the model itself
    # Return nothing
    def enable_persistence(self) -> None:

        self.manager.enable_persistence()
        self.refresh()

    # disable_persistence - Function in charge of deactivating the persistence
    # Expect the reference of the model itself
    # Return nothing
    def disable_persistence(self) -> None:

        self.manager.disable_persistence()
        self.refresh()

    # reboot_system - Function in charge of simulatin the reboot of the system
    # Expect the reference of the model itself
    # Return nothing
    def reboot_system(self) -> None:

        self.manager.simulate_reboot()
        self.refresh()