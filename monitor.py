
import psutil
import platform
import socket
import time


def get_system_info():
    return {
        "hostname": socket.gethostname(),
        "system": platform.system(),
        "architecture": platform.machine(),
        "uptime": time.time() - psutil.boot_time()
    }


def get_cpu():
    return psutil.cpu_percent(interval=1)


def get_memory():
    memory = psutil.virtual_memory()

    return {
        "total": round(memory.total / (1024 ** 3), 2),
        "used": round(memory.used / (1024 ** 3), 2),
        "percent": memory.percent
    }


def get_disk():
    disk = psutil.disk_usage("/")

    return {
        "total": round(disk.total / (1024 ** 3), 2),
        "used": round(disk.used / (1024 ** 3), 2),
        "percent": disk.percent
    }


def get_processes():

    processes = []

    for process in psutil.process_iter(
        ["pid", "name", "memory_percent"]
    ):

        try:
            processes.append({
                "pid": process.info["pid"],
                "name": process.info["name"] or "Unknown",
                "memory_percent": process.info["memory_percent"] or 0
            })

        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    processes.sort(
        key=lambda p: p["memory_percent"],
        reverse=True
    )

    return processes[:10]
