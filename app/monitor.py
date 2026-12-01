
import subprocess
import datetime
import os
import platform
import socket
import time
import psutil


def get_system_info():
    """Return basic system information."""

    return {
        "hostname": socket.gethostname(),
        "kernel": platform.release(),
        "platform": platform.system(),
        "uptime": round(time.time() - psutil.boot_time(), 2)
    }


def get_resource_usage():
    """Return CPU and memory usage."""

    memory = psutil.virtual_memory()

    return {
        "cpu_percent": psutil.cpu_percent(interval=0.5),
        "memory_percent": memory.percent,
        "memory_used": round(memory.used / (1024 ** 3), 2),
        "memory_total": round(memory.total / (1024 ** 3), 2)
    }


def get_processes():
    """Return running processes."""

    processes = []

    for process in psutil.process_iter(
        ["pid", "name", "status"]
    ):
        try:
            processes.append(process.info)
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    return processes[:20]


def get_container_info():
    """Return container-specific information."""

    return {
        "hostname": socket.gethostname(),
        "is_container": os.path.exists("/.dockerenv")
    }




EVENT_LOG = "/data/events.log"


def log_event(message):
    """Save an event to the persistent log file."""

    timestamp = datetime.datetime.now().isoformat()

    with open(EVENT_LOG, "a") as file:
        file.write(f"[{timestamp}] {message}\n")


def run_sleep_command():
    """Execute sleep 10 and record the operation."""

    try:
        result = subprocess.run(
            ["sleep", "10"],
            capture_output=True,
            text=True,
            timeout=15
        )

        log_event("sleep 10 command executed successfully")

        return {
            "status": "success",
            "message": "sleep 10 executed successfully"
        }

    except Exception as error:

        log_event(f"sleep command failed: {error}")

        return {
            "status": "error",
            "message": str(error)
        }


def get_events():
    """Read saved events."""

    try:
        with open(EVENT_LOG, "r") as file:
            return file.readlines()[-50:]

    except FileNotFoundError:
        return []




NGINX_ACCESS_LOG = "/shared_logs/access.log"


def get_nginx_logs():
    try:
        with open(NGINX_ACCESS_LOG, "r") as file:
            return file.readlines()[-20:]

    except FileNotFoundError:
        return []
