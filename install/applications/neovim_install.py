import os

from pathlib import Path
from typing import Callable

from .utils import is_installed


def install_neovim(
    package_manager_installation_function: Callable[[], str]
) -> None:

    # Use packages manager to install neovim
    if not is_installed('nvim'):
        os.system(
            f'sudo {package_manager_installation_function()} neovim tree-sitter fzf --noconfirm'
        )
        print('Neovim installation finished.')

    # Symlinking configuration
    configuration_path = Path().home().joinpath('.config/nvim')
    if not configuration_path.exists():
        configuration_path.symlink_to(
            Path(__file__).parents[2].joinpath('config/nvim')
        )


