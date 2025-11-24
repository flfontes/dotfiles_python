from typing import Callable


def detect_distro() -> str:
    """
    Detects which Linux distro is installed in the system.
    """

    with open("/etc/os-release") as file:
        return (
            [line for line in file if line.startswith("NAME=")][0]
            .replace("NAME=", "")
            .replace('"', "")
            .strip()
        )


def pick_package_manager() -> None:
    """
    Exposes functions related to the package manager of the installed Linux distro.
    """

    match detect_distro():
        case "Arch Linux":
            from systems.arch import install_packages, update_packages

            return (install_packages, update_packages)
        case "Fedora":
            from systems.fedora import install_packages, update_packages

            return (install_packages, update_packages)
        case _:
            return None


def install_system():
    """
    Interface to install systems
    """

    return pick_package_manager()
