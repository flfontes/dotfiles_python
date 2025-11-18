def install_packages() -> str:
    '''
        Returns partial command for package installation in Arch Linux.
    '''
    return 'pacman -S'

def update_packages() -> str:
    '''
        Returns partial command for package update in Arch Linux.
    '''
    return 'pacman -Syu'
