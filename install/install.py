#! /usr/bin/env python

import os

from applications import install_applications
from systems import start_install


def main() -> None:
    install_packages, update_packages = start_install()

    # Update system
    os.system(f"sudo {update_packages()} --noconfirm")

    # Install every application
    install_applications(install_packages)


if __name__ == "__main__":
    main()
