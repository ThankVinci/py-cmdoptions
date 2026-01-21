from py_cmdoptions.executor import Executor, Option, OptionSet

class Python(Executor):
    cmd:str = 'python'

class Version(Option):
    opt:str = '--version'

class Module(Option):
    opt:str = '-m'
    options:OptionSet
    
    def __init__(self):
        self.options = OptionSet()
        super().__init__()
    
    def __str__(self):
        arg = []
        option = super().__str__()
        options = f'{self.options}'
        if(len(option) > 0):
            arg.append(option)
        if(len(options) > 0):
            arg.append(options)
        return ' '.join(f'{__}' for __ in arg)

    def addOption(self, option:Option):
        self.options.addOption(option)

class Pip(Option):
    opt:str = 'pip'

def main():
    py = Python()
    py.addOption(Version())
    py.execute()

    py.clearOption()
    
    mod = Module()
    mod.addOption(Pip('list'))

    
    py.addOption(mod)
    py.execute()


if __name__ == '__main__':
    main()