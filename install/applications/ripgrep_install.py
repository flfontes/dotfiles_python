### CHANGE STARSHIP to RIPGREP
import os

from pathlib import Path
from typing import Callable

from .utils import add_config_to_shell_file, determine_shell, is_installed


def get_configuration() -> list[str]:
    shell = determine_shell()

    match shell:
        case 'bash':
            configuration = [
                '# Starship configuration location',
                'export STARSHIP_CONFIG=~/.config/starship/starship.toml\n',
                 f'# Starship {shell} self-start command',
                'eval "$(starship init bash)"'
            ]
        case 'zsh':
            configuration = [
                '# Starship configuration location',
                'export STARSHIP_CONFIG=~/.config/starship/starship.toml',
                f'# Starship {shell} self-start command',
                'eval "$(starship init zsh)"'

            ]
        case _:
            raise Exception('Shell not recognized.')

    return configuration


def install_starship(
    package_manager_installation_function: Callable[[], str]
) -> None:

    # Use package manager to install Starship shell prompt
    if not is_installed('starship'):
        os.system(f'sudo {package_manager_installation_function()} starship --noconfirm')
        print('Starship installation finished.')

    # Symlinking configuration
    configuration_path = Path().home().joinpath('.config/starship')
    if not configuration_path.exists():
        configuration_path.symlink_to(
            Path(__file__).parents[2].joinpath('config/starship')
        )

    # Add self-start command to bash consiguration
    configuration = get_configuration()
    add_config_to_shell_file(
        config_lines = get_configuration(),
        app_name = 'starship'
    )



