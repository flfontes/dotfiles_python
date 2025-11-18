import os

import requests

from .utils import (
    clean_up_after_installation,
    get_installation_shell_script,
    is_installed,
    run_installation_shell_script
)



def install_duckdb():

    # Install DuckDB
    if not is_installed('duckdb'):
        filename = 'duckdb_installation_script.sh',
        get_installation_shell_script(
            filename = filename,
            url = 'https://install.duckdb.org ',
        )
        run_installation_shell_script(
            filename = filename
        )
        clean_up_after_installation(
            filename = filename
        )
        print('DuckDB installation finished.')

