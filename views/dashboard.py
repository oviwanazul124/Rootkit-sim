#====================================================================================================
#
#                                  Dashboard
#  Date: 15-12-2026
#  Charge: Responsible to display information
#
#====================================================================================================

import customtkinter as ctk

from core.system_monitor import SystemMonitor
from core.system_state import SystemState

# Dashboard class, in charge of managing the dashboard
class Dashboard(ctk.CTkFrame):

    def __init__(self, parent, simulation_state: SystemState) -> None:
        super().__init__(parent, fg_color= "transparent")

        self.simulation_state = simulation_state

        self.system_info = SystemMonitor.get_system_info()

        self.grid_columnconfigure((0, 1), weight=1)
        self.grid_rowconfigure(4, weight=1)

        self.create_widgets()
        self.refresh()
        self.update_monitor()


    # create_widgets - Function in charge of creating the widges of the dashboard
    # Expect only the reference to the model itself
    # Returns nothing
    def create_widgets(self) -> None:

        # Header for the widget
        ctk.CTkLabel(
            self,
            text="Dashboard del sistema",
            font=("Arial", 30, "bold")
        ).grid(
            row=0, column=0,
            columnspan=2, sticky="w",
            padx=20, pady=(20, 0)
        )

        # Status label for the widget
        self.status_label = ctk.CTkLabel(
            self,
            text="Simulación lista",
            text_color="#4ADE80",
            font=("Arial", 14)
        )

        self.status_label.grid(
            row=1, column=0,
            columnspan=2, sticky="w",
            padx=20, pady=(0, 15)
        )

        # Status card for processes
        self.process_count = self.create_card(
            "Procesos", 2, 0, "#60A5FA"
        )

        # Status card for files
        self.file_count = self.create_card(
            "Archivos", 2, 1, "#60A5FA"
        )

        # Status card for hidden objects
        self.hidden_count = self.create_card(
            "Objetos ocultos", 3, 0, "#FBBF24"
        )

        # Status card for the rootkit status
        self.rootkit_status = self.create_card(
            "Estado del rootkit", 3, 1, "#4ADE80"
        )

        # System overivew
        overview = ctk.CTkFrame(
            self, fg_color="#1A2130"
        )

        overview.grid(
            row=4, column=0,
            columnspan=2, sticky="nsew",
            padx=10, pady=10
        )

        ctk.CTkLabel(
            overview,
            text="Vista del sistema",
            font=("Arial", 18, "bold")
        ).pack(anchor="w", padx=20, pady=10)

        self.overview_label = ctk.CTkLabel(
            overview,
            text="",
            justify="left",
            font=("Arial", 14)
        )

        self.overview_label.pack(
            anchor="w", padx=20, pady=10
        )

        # Monitor overview

        self.monitor_label = ctk.CTkLabel(
            overview,
            text="",
            justify="left",
            font=("Consolas", 14),
            text_color="#60A5FA"
        )

        self.monitor_label.pack(
            anchor="w",
            padx=20,
            pady=10
        )

        # Event Log     
        ctk.CTkLabel(
            self,
            text="Eventos recientes",
            font=("Arial", 18, "bold")
        ).grid(
            row=5, column=0,
            columnspan=2, sticky="w",
            padx=20, pady=(10, 0)
        )

        self.event_log = ctk.CTkTextbox(
            self,
            height=130,
            fg_color="#0B1019",
            text_color="#4ADE80",
            font=("Consolas", 13)
        )

        self.event_log.grid(
            row=6, column=0,
            columnspan=2, sticky="ew",
            padx=10, pady=10
        )

    # create_card - Function in charge of creating the cards in the dashboard
    # Expected the reference to the model itself, a string that is the title, two int referencing the row and column
    # and at last the color
    # Returns a reference to a ctk.CTkLabel
    def create_card(self, title : str, row : int, column : int, color: str) -> ctk.CTkLabel:

        # Card creation

        card = ctk.CTkFrame(
            self,
            fg_color="#1A2130",
            corner_radius=12
        )

        card.grid(
            row=row, column=column,
            padx=10, pady=10,
            sticky="nsew"
        )

        ctk.CTkLabel(
            card,
            text=title,
            text_color="#94A3B8",
            font=("Arial", 14)
        ).pack(anchor="w", padx=20, pady=(15, 0))

        value_label = ctk.CTkLabel(
            card,
            text="0",
            text_color=color,
            font=("Arial", 30, "bold")
        )

        value_label.pack(
            anchor="w",
            padx=20,
            pady=(0, 15)
        )

        return value_label


    # refresh - Function in charge of refreshing the information on the dashboard
    # Expect the reference of the own model
    # Returns nothing
    def refresh(self) -> None:


        # Updating the process count
        self.process_count.configure(
            text=str(len(self.simulation_state.processes))
        )

        # Updating the files count
        self.file_count.configure(
            text=str(len(self.simulation_state.files))
        )

        # Updating the hidden proccess / files count
        hidden = (
            len(self.simulation_state.hidden_processes)
            + len(self.simulation_state.hidden_files)
        )

        self.hidden_count.configure(text=str(hidden))

        # Updating the state of the simulation
        active = self.simulation_state.rootkit_active

        self.rootkit_status.configure(
            text="Activo" if active else "Inactivo",
            text_color="#4ADE80" if active else "#EF4444"
        )

        # Updating the state of the persistence
        persistence = (
            "Activado"
            if self.simulation_state.persistence_enabled
            else "Desactivado"
        )

        # Updating the overview of the configuration
        self.overview_label.configure(
            text=(
                "Entorno: Sistema Operativo Simulado\n"
                f"Persistencia: {persistence}\n"
                f"Reinicios: {self.simulation_state.reboot_count}\n"
                f"Objetos ocultos: {hidden}\n"
            )
        )

        self.event_log.configure(state="normal")
        self.event_log.delete("1.0", "end")

        # Cycle for the events present, and show them
        for event in self.simulation_state.events:
            self.event_log.insert("end", event + "\n")

        self.event_log.see("end")
        self.event_log.configure(state="disabled")


    # update_monitor - Function in charge of updating the monitor 
    # Expect the reference to the model itself
    # Returns nothing
    def update_monitor(self) -> None:

        usage = SystemMonitor.get_system_usage()


        # Text to show
        self.monitor_label.configure(
            text=(
                f"OS: {self.system_info['os']}"
                f"{self.system_info['version']}\n"
                f"CPU: {usage['cpu']}%\n"
                f"RAM: {usage['ram']}%\n"
                f"Disk: {usage['disk']}%\n"
                f"Procesos de Windows: {usage['process_count']}"
            )
        )

        # Process to update the set of data
        self.monitor_job = self.after(
            1000,
            self.update_monitor
        )


    # destroy - Function in charge of destroying the monitor job
    # Expect the reference to the model itself
    # Returns nothing
    def destroy(self) -> None:

        if self.monitor_job is not None:

            self.after_cancel(self.monitor_job)
            self.monitor_job = None

        super().destroy()