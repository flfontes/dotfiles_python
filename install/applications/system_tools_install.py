import os

from typing import Callable

from .utils import is_installed


def return_system_tools_to_install() -> list[str]:
    return [
        "cronie",
        "exa",
        "impala",
        "ripgrep",
        "zoxide",
    ]


def install_system_tools(
    package_manager_installation_function: Callable[[], str],
) -> None:
    tool_list = return_system_tools_to_install()

    for tool in tool_list:
        if not is_installed(tool):
            os.system(
                f"sudo {package_manager_installation_function()} {tool} --noconfirm"
            )
