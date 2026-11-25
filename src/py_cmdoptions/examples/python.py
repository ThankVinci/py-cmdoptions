from py_cmdoptions.executor import Executor, Option
import os

class Python(Executor):
    cmd:str = 'python'

class Version(Option):
    opt:str = '--version'

class Module(Option):
    opt:str = '-m'

class Pip(Option):
    opt:str = 'pip'

def main():
    py = Python()
    py.addOption(Version())
    py.shell(successmsg='success', failedmsg='failed', bQuiet=False)
    
    py.clearOptions()
    
    py.addOption(Module(Pip('list')))
    py.shell(successmsg='success', failedmsg='failed')


if __name__ == '__main__':
    main()