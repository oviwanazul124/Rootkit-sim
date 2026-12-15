#====================================================================================================
#
#                                  files view
#  Date: 15-12-2026
#  Charge: Charge on working on the file view
#
#====================================================================================================

import customtkinter as ctk

from core.system_state import SystemState
from core.file_manager import FileManager

# Class in charge of the file view system
class FilesView(ctk.CTkFrame):

    def __init__(
        self,
        parent,
        simulation_state: SystemState
    ) -> None:

        super().__init__(parent, fg_color="transparent")

        self.simulation_state = simulation_state
        self.manager = FileManager(simulation_state)

        self.grid_columnconfigure((0, 1), weight=1)
        self.grid_rowconfigure(2, weight=1)

        self.create_widgets()
        self.refresh()


     # create_widgets - Function in charge of creating the widges of the files view
    # Expect only the reference to the model itself
    # Returns nothing
    def create_widgets(self) -> None:

        # Header
        ctk.CTkLabel(
            self,
            text="Ocultación de archivos",
            font=("Arial", 30, "bold")
        ).grid(
            row=0, column=0,
            columnspan=2,
            sticky="w",
            padx=20, pady=20
        )

        # File counters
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

        # File panels
        self.underlying_view = self.create_panel(
            "Sistema real", 0
        )

        self.visible_view = self.create_panel(
            "Explorador de archivos simulado", 1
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

        self.file_selector = ctk.CTkOptionMenu(
            controls,
            values=self.manager.get_all_files()
        )

        self.file_selector.grid(
            row=0, column=0,
            sticky="ew",
            padx=15, pady=15
        )

        self.file_selector.set("demo.txt")

        # Hide button
        ctk.CTkButton(
            controls,
            text="Ocultar Archivo",
            fg_color="#991B1B",
            hover_color="#7F1D1D",
            command=self.hide_selected
        ).grid(
            row=0, column=1,
            padx=10, pady=15
        )

        # Restore button
        ctk.CTkButton(
            controls,
            text="Restaurar Archivo",
            command=self.restore_selected
        ).grid(
            row=0, column=2,
            padx=10, pady=15
        )

        # Feedback
        self.feedback_label = ctk.CTkLabel(
            self,
            text="Simulación de archivos esta listo.",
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

    # refresh - Function in charge of refreshing the information on the file view
    # Expect the reference of the own model
    # Returns nothing
    def refresh(self) -> None:

        for widget in self.underlying_view.winfo_children():
            widget.destroy()

        for widget in self.visible_view.winfo_children():
            widget.destroy()

        all_files = self.manager.get_all_files()
        visible_files = self.manager.get_visible_files()

        for file in all_files:

            is_hidden = file not in visible_files

            ctk.CTkLabel(
                self.underlying_view,
                text=file,
                font=("Consolas", 15),
                text_color=(
                    "#FBBF24" if is_hidden else "#E2E8F0"
                )
            ).pack(
                anchor="w",
                padx=15, pady=8
            )

        for file in visible_files:

            ctk.CTkLabel(
                self.visible_view,
                text=file,
                font=("Consolas", 15),
                text_color="#E2E8F0"
            ).pack(
                anchor="w",
                padx=15, pady=8
            )

        total = len(all_files)
        visible = len(visible_files)

        self.counter_label.configure(
            text=(
                f"Total: {total}  |  "
                f"Visible: {visible}  |  "
                f"Oculto: {total - visible}"
            )
        )

    def hide_selected(self) -> None:

        file = self.file_selector.get()

        if self.manager.hide_file(file):

            self.feedback_label.configure(
                text=f"[SIM] {file} ha sido ocultado.",
                text_color="#FBBF24"
            )

        else:

            self.feedback_label.configure(
                text="El archivo ya esta ocultado o no es valido.",
                text_color="#EF4444"
            )

        self.refresh()

    def restore_selected(self) -> None:

        file = self.file_selector.get()

        if self.manager.restore_file(file):

            self.feedback_label.configure(
                text=f"[SIM] {file} restaurado.",
                text_color="#4ADE80"
            )

        else:

            self.feedback_label.configure(
                text="El archivo no estaba ocultado.",
                text_color="#EF4444"
            )

        self.refresh()