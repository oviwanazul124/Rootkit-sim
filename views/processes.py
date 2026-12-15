#====================================================================================================
#
#                                  test processes
#  Date: 15-12-2026
#  Charge: Display and control the process simulation
#
#====================================================================================================

import customtkinter as ctk

from core.system_state import SystemState
from core.process_manager import ProcessManager

# Class in charge of managing the view of the processes
class ProcessesView(ctk.CTkFrame):

    def __init__(
        self,
        parent,
        simulation_state: SystemState
    ) -> None:

        super().__init__(parent, fg_color="transparent")

        self.simulation_state = simulation_state

        self.manager = ProcessManager(
            self.simulation_state
        )

        self.grid_columnconfigure((0, 1), weight=1)
        self.grid_rowconfigure(2, weight=1)

        self.create_widgets()
        self.refresh()


    # create_widgets - Function in charge of creating the widges of the processes
    # Expect only the reference to the model itself
    # Returns nothing
    def create_widgets(self) -> None:

        # Header
        ctk.CTkLabel(
            self,
            text="Ocultación de procesos",
            font=("Arial", 30, "bold")
        ).grid(
            row=0, column=0,
            columnspan=2,
            sticky="w",
            padx=20, pady=20
        )

        # Process counter
        self.counter_label = ctk.CTkLabel(
            self,
            text="",
            font=("Arial", 16),
            text_color="#60A5FA"
        )

        self.counter_label.grid(
            row=1, column=0,
            columnspan=2,
            sticky="w",
            padx=20, pady=10
        )

        # Process panels
        self.underlying_view = self.create_panel(
            "Estado real del sistema", 0
        )

        self.visible_view = self.create_panel(
            "Estado simulado del sistema", 1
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

        controls.grid_columnconfigure(0, weight=1)

        self.process_selector = ctk.CTkOptionMenu(
            controls,
            values=self.manager.get_all_processes()
        )

        self.process_selector.grid(
            row=0, column=0,
            sticky="ew",
            padx=15, pady=15
        )

        self.process_selector.set("demo.exe")

        ctk.CTkButton(
            controls,
            text="Ocultar proceso",
            fg_color="#991B1B",
            hover_color="#7F1D1D",
            command=self.hide_selected
        ).grid(
            row=0, column=1,
            padx=10, pady=15
        )

        ctk.CTkButton(
            controls,
            text="Mostrar proceso",
            command=self.restore_selected
        ).grid(
            row=0, column=2,
            padx=10, pady=15
        )

        # Feedback
        self.feedback_label = ctk.CTkLabel(
            self,
            text="La simulación esta lista.",
            text_color="#4ADE80"
        )

        self.feedback_label.grid(
            row=4, column=0,
            columnspan=2,
            sticky="w",
            padx=20, pady=10
        )

    def create_panel(
        self,
        title: str,
        column: int
    ) -> ctk.CTkScrollableFrame:

        panel = ctk.CTkScrollableFrame(
            self,
            label_text=title,
            fg_color="#1A2130"
        )

        panel.grid(
            row=2, column=column,
            sticky="nsew",
            padx=10, pady=10
        )

        return panel

    def refresh(self) -> None:

        # Clear previous widgets
        for widget in self.underlying_view.winfo_children():
            widget.destroy()

        for widget in self.visible_view.winfo_children():
            widget.destroy()

        # Obtain simulated process records
        all_processes = self.manager.get_all_processes()
        visible_processes = self.manager.get_visible_processes()

        # Underlying state panel
        for process in all_processes:

            ctk.CTkLabel(
                self.underlying_view,
                text=process,
                font=("Consolas", 15),
                text_color="#E2E8F0"
            ).pack(
                anchor="w",
                padx=15, pady=8
            )

        # Simulated user panel
        for process in visible_processes:

            ctk.CTkLabel(
                self.visible_view,
                text=process,
                font=("Consolas", 15),
                text_color="#E2E8F0"
            ).pack(
                anchor="w",
                padx=15, pady=8
            )

        # Update counters
        total = len(all_processes)
        visible = len(visible_processes)

        self.counter_label.configure(
            text=(
                f"Total: {total}  |  "
                f"Visible: {visible}  |  "
                f"Ocultos: {total - visible}"
            )
        )

    def hide_selected(self) -> None:

        process = self.process_selector.get()

        if self.manager.hide_process(process):

            self.feedback_label.configure(
                text=f"[SIM] {process} ha sido ocultado.",
                text_color="#FBBF24"
            )

        else:

            self.feedback_label.configure(
                text="El proceso esta ocultado o no es valido.",
                text_color="#EF4444"
            )

        self.refresh()

    def restore_selected(self) -> None:

        process = self.process_selector.get()

        if self.manager.restore_process(process):

            self.feedback_label.configure(
                text=f"[SIM] {process} se ha restaurado.",
                text_color="#4ADE80"
            )

        else:

            self.feedback_label.configure(
                text="El proceso no estaba ocultado.",
                text_color="#EF4444"
            )

        self.refresh()