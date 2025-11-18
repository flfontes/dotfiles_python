import os

from typing import Callable

from .utils import is_installed

def install_calibre(
        package_manager_installation_function: Callable[[], str]
) -> None:
    if not is_installed('calibre'):
        os.system(f'sudo {package_manager_installation_function()} calibre --noconfirm')
        print('Calibre installation finished.')
