from typing import Callable

from .calibre_install import install_calibre
from .duckdb_install import install_duckdb
from .neovim_install import install_neovim
from .starship_install import install_starship
from .system_tools_install import install_system_tools
from .tmux_install import install_tmux
from .uv_install import install_uv
from .zoxide_install import install_zoxide


def install_applications(package_manager_function: Callable[[], str]) -> None:
    print("Applications installation started...")

    install_system_tools(package_manager_function)

    install_duckdb()

    install_calibre(package_manager_function)

    install_neovim(package_manager_function)

    install_starship(package_manager_function)

    install_tmux(package_manager_function)

    install_uv()

    install_zoxide(package_manager_function)
