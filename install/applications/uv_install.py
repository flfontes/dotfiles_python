import os

import requests

from .utils import (
    clean_up_after_installation,
    get_installation_shell_script,
    is_installed,
    run_installation_shell_script
)


def return_tools_to_install() -> dict[str]:
    return {
        'cronboard': 'git+https://github.com/antoniorodr/cronboard',
        'httpie': 'httpie',
    }

def install_uv_tools(list_of_tools: list[str]) -> None:
    for tool in list_of_tools:
        if not is_installed(tool):
            os.system(f'uv tool install {list_of_tools[tool]}')

def install_uv():

    # Install uv
    if not is_installed('uv'):
        filename = 'uv_shell_script.sh'
        get_installation_shell_script(
            filename = filename,
            url = 'https://astral.sh/uv/install.sh'
        )
        run_installation_shell_script(
            filename = filename
        )
        clean_up_after_installation(
            filename = filename
        )
        print('Uv installation finished.')

    # Install tools
    install_uv_tools(
        return_tools_to_install()
    )
