#====================================================================================================
#
#                                  main
#  Date: 15-12-2026
#  Charge: Running the main program  
#
#====================================================================================================

import customtkinter as ctk

from core.system_state import SystemState
from views.dashboard import Dashboard
from views.processes import ProcessesView
from views.files import FilesView
from views.persistence import PersistenceView

# Set the appareance of the window itself
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


# Definition of the class app, main runner for the application
class App(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("Simulador de Rootkit")
        self.geometry("1100x760")
        self.minsize(850, 700)
        self.configure(fg_color="#10141E")

        self.simulation_state = SystemState()

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.create_sidebar()

        self.content = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        self.content.grid(
            row=0, column=1,
            sticky="nsew", padx=10, pady=10
        )

        self.current_view = None

        self.show_dashboard()


    # create_sidebar - Function in charge of generating and creating the sidebar for navigation
    # Expect only the reference to the model itself
    # Dosen't return anything
    def create_sidebar(self) -> None:
        # Create the sidebar container
        sidebar = ctk.CTkFrame(
            self,
            width=210,
            corner_radius=0,
            fg_color="#1A2130"
        )

        sidebar.grid(
            row=0, column=0, sticky="ns"
        )

        sidebar.grid_propagate(False)

        # Sidebar title
        ctk.CTkLabel(
            sidebar,
            text="ROOTKIT LAB",
            font=("Arial", 22, "bold"),
            text_color="#60A5FA"
        ).pack(pady=(30, 5))

        # Sidebar subtitle
        ctk.CTkLabel(
            sidebar,
            text="Simulador",
            text_color="#94A3B8"
        ).pack(pady=(0, 30))

        # Navigation dictionary
        modules = {
            "Dashboard": self.show_dashboard,

            "Process concealment": self.show_processes,

            "File concealment": self.show_files,

            "Persistence": self.show_persistence,
        }

        # Generate navigation buttons
        for module, command in modules.items():

            ctk.CTkButton(
                sidebar,
                text=module,
                command=command,
                anchor="w",
                height=42,
                fg_color="transparent",
                hover_color="#23477D"
            ).pack(
                fill="x",
                padx=12,
                pady=4
            )

        # Reset button
        ctk.CTkButton(
            sidebar,
            text="Reiniciar simulacion",
            fg_color="#991B1B",
            hover_color="#7F1D1D",
            height=40,
            command=self.reset_simulation
        ).pack(
            side="bottom",
            fill="x",
            padx=12,
            pady=20
        )

    # clear_view - Function in charge of resetting the view of the user
    # Expect the reference to the model itself
    # Returns nothing
    def clear_view(self) -> None:

        if self.current_view is not None:
            self.current_view.destroy()

    # show_dashboard - Function in charge of showing the configured dashboard
    # Expect the reference to the model itself
    # Returns nothing
    def show_dashboard(self) -> None:

        self.clear_view()

        self.current_view = Dashboard(
            self.content,
            self.simulation_state
        )

        self.current_view.pack(
            fill="both", expand=True
        )

    # show_placeholder - Function in charge of showing a placeholder page, till the module is developed
    # Expect the name of the module itself and the reference of the model itself
    # Return nothing
    def show_placeholder(self, name : str) -> None:

        self.clear_view()

        # Creating of the placeholder page itself
        self.current_view = ctk.CTkFrame(
            self.content,
            fg_color="transparent"
        )

        self.current_view.pack(
            fill="both", expand=True
        )

        ctk.CTkLabel(
            self.current_view,
            text=name,
            font=("Arial", 28, "bold")
        ).pack(pady=(40, 10))

        ctk.CTkLabel(
            self.current_view,
            text="Modulo en desarrollo.",
            text_color="#94A3B8"
        ).pack()

    # reset_simulation - Function in charge of resetting the simulation
    # Expect the referente of the module itself
    # Returns nothing
    def reset_simulation(self) -> None:

        self.simulation_state.reset()
        self.simulation_state.add_event("Simulacion reiniciada.")
        self.show_dashboard()


    # show_processes - Function in charge of showing the process active
    # Expect the reference of the module itself
    # Returns nothing
    def show_processes(self) -> None:

        self.clear_view()

        self.current_view = ProcessesView(
            self.content,
            self.simulation_state
        )

        self.current_view.pack(
            fill="both",
            expand=True
        )

    # show_files - Function in charge of showing the files active
    # Expect the reference of the module itself
    # Returns nothing
    def show_files(self) -> None:

        self.clear_view()

        self.current_view = FilesView(
            self.content,
            self.simulation_state
        )

        self.current_view.pack(
            fill="both",
            expand=True
        )


    # show_persistence - Function in charge of showing the persistence active
    # Expect the reference of the module itself
    # Returns nothing
    def show_persistence(self) -> None:

        self.clear_view()

        self.current_view = PersistenceView(
            self.content,
            self.simulation_state
        )

        self.current_view.pack(
            fill="both",
            expand=True
        )

if __name__ == "__main__":
    app = App()
    app.mainloop()