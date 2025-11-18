import os
import shutil

from pathlib import Path


def determine_shell():
    return os.environ['SHELL'].split('/')[-1]


def is_installed(application_name: str) -> bool:
    return shutil.which(application_name) is not None


def add_config_to_shell_file(config_lines: list[str], app_name: str) -> None:
    shell = determine_shell()

    finished_message = f'Configuration for {app_name} in {shell} finished.'

    match shell:
        case 'bash':
            if not check_if_config_exists(config_lines, '.bashrc'):
                insert_config_lines_in_config_file(config_lines, '.bashrc')
                print(finished_message)
                return

        case 'zsh':
            if not check_if_config_exists(config_lines, '.zshrc'):
                insert_config_lines_in_config_file(config_lines, '.zshrc')
                print(finished_message)
                return

        case _:
            raise Exception('Shell not recognized.')

    print(f'Configuration for {app_name} already exists.')


def check_if_config_exists(config_lines: list[str], config_file: str) -> bool:
    config_file_path = Path().home().joinpath(config_file)

    with open(config_file_path, 'r') as file:
        lines = file.readlines()

    for line in lines:
        for config_line in config_lines:
            if line.startswith(config_line):
                return True

    return False


def insert_config_lines_in_config_file(
        config_lines: list[str], config_file: str
) -> None:
    config_file_path = Path().home().joinpath(config_file)

    with open(config_file_path, 'a') as file:
        file.write('\n')
        for line in config_lines:
            file.write(line)
            file.write('\n')


def get_installation_shell_script(
    filename: str,
    url: str,
) -> None:
    with open(filename, 'w') as file:
        script = requests.get(url)
        file.write(script.text)


def run_installation_shell_script(filename: str) -> None:
    os.system(f'sh {filename}')


def clean_up_after_installation(filename: str) -> None:
    if os.path.exists(f'./{filename}'):
        os.remove(f'./{filename}')

