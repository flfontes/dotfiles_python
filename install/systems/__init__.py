import platform

# Checks system and imports the necessary script
match platform.system():
    case "Linux":
        from systems.linux_install import install_system
    case _:
        print("System not implemented.")
        exit()


def start_install() -> None:
    return install_system()
