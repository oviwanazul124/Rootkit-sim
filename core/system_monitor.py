#====================================================================================================
#
#                                  SYSTEM MONITOR
#  Date: 15-12-2026
#  Charge: Oriented to get data of the host that is running the current system
#
#====================================================================================================

import platform
import psutil
import os


# Class in charge of monitoring the state of the host system
class SystemMonitor: 

    # get_system_info - Function to get info about the operating system that is running the simulation
    # Returns a set of data in relation of the OS
    @staticmethod
    def get_system_info() -> dict[str, str | int | float | None]:
        return {
            "os": platform.system(),
            "version": platform.release(),
            "architecture": platform.machine(),
            "hostname": platform.node(),
            "cpu_cores": psutil.cpu_count(),
            "total_ram": round(
                psutil.virtual_memory().total / (1024 ** 3), 2
            )
        }

    # get_system_usage - Function to get info about the usage of the operating system that is running the simulation
    # Returns a set of data in relation of the OS
    @staticmethod
    def get_system_usage() -> dict[str, str | int | float | None]:
        return {
            "cpu": psutil.cpu_percent(interval=None),
            "ram": psutil.virtual_memory().percent,
            "disk": psutil.disk_usage(
                os.environ.get("SystemDrive", "C:") + "\\"
            ).percent,
            "process_count": len(psutil.pids())
        }