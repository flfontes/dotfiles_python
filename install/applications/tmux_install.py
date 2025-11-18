import os

from pathlib import Path
from typing import Callable

from .utils import is_installed

def install_tmux(
    package_manager_installation_function: Callable[[], str]
) -> None:

    # Use package manager to install tmux
    if not is_installed('tmux'):
        os.system(f'sudo {package_manager_installation_function()} tmux --noconfirm')
        print('Tmux installation finished.')

    # Symlinking configuration
    configuration_path = Path().home().joinpath('.config/tmux')
    if not configuration_path.exists():
        configuration_path.symlink_to(
            Path(__file__).parents[2].joinpath('config/tmux')
        )
