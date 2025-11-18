import os

from pathlib import Path
from typing import Callable

from .utils import is_installed

def install_eza(
    package_manager_installation_function: Callable[[], str]
) -> None:

    # Use package manager to install tmux
    if not is_installed('eza'):
        os.system(f'sudo {package_manager_installation_function()} eza --noconfirm')
        print('Eza installation finished.')

    # Symlinking configuration
    configuration_path = Path().home().joinpath('.config/eza')
    if not configuration_path.exists():
        configuration_path.symlink_to(
            Path(__file__).parents[2].joinpath('config/eza')
        )
