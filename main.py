import time
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.live import Live
from rich.text import Text


from monitor import (

    get_system_info,
    get_cpu,
    get_memory,
    get_disk,
    get_processes

    )

console = Console()



def dashboard():
    info = get_system_info()
    cpu = get_cpu()
    memory =get_memory()
    disk = get_disk()
    table = Table(title="ARCH NIGHT HAWK")
    table.add_column("Component",style="cyan")
    table.add_column("Usage",style="green")
    table.add_row("CPU",f"{cpu}%")
    table.add_row("RAM",f'{memory["used"]} /{memory["total"]}GB'f'({memory["percent"]}%)')
    table.add_row("Disk",f'{disk["used"]} / {disk["total"]}GB'f'({disk["percent"]}%)')
    uptime = int(info["uptime"])
    hours,remainder = divmod(uptime,3600)
    minutes = remainder // 60
    processes = Table(title="Top 10 Memory Processes")
    processes.add_column("PID")
    processes.add_column("Process")
    processes.add_column("RAM %")
    for process in get_processes():
        processes.add_row(

            str(process["pid"]),
            str(process["name"]),
            f'{process["memory_percent"]:.2f}%'

            )

    heading = Text(
            f'ARCH-NIGHT-HAWK |{info["architecture"]}',
            style="bold cyan"
            )


    return (
            Panel(heading),
            table,
            processes,
            Panel(f"Uptime: {hours}h{minutes}m")

            )

if __name__ == "__main__":
    for component in dashboard():
        console.print(component)
