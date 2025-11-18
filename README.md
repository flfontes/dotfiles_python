# Personal Dotfiles

Dotfiles are a way to preserve and restore systems' configurations, very common in UNIX-based systems. A dotfiles repository is normally composed of the various configuration files required for the system to work as the user intends and a number of scripts required to setup everything as needed. These scripts are traditionally written in a shell scripting language (such as Bash) and perform a variaty of tasks such as installing applications or creating symbolic links between the dotfiles and the default configuration paths. While I can write some Bash, I do not consider myself fluent and previous iterations of my dotfiles were a collection of poorly written Bash scripts of my own creation and bits and pieces of copy-pasted code that I had little understanding of what was doing. I could (and likely should) devote more time to properly learn bash-scripting, but, in the meantime, I decided to use a scripting language that I am more familiar with to provide the same functionality as Bash: in my case, this language is Python.

Hence, this repository contains my work-in-progress dotfiles written primarily in Python. Currently, my operating systems of choice are Linux-based, so the dotfiles are written with that in mind, even if I tried to make them modular and adaptable to other operating systems. My primary Linux distribution is, as of now, Arch Linux (even if I also use Fedora on occasion), so most of the configurations are optimized to that distro. Feel free to steal what you need and copy what you want, always with the knowledge that this is a work-in-progress and a personal configuration, meaning that what works for me may or may not work for you. Any comments and contributions are always welcome, but will, as expected, be filtered to my particular needs and expectations. I hope that, even if you do not use any of the code, you enjoy the repository and the code within.


## Installation

-- TODO

## Roadmap

* Create a CLI tool to pick-and-choose what to install
