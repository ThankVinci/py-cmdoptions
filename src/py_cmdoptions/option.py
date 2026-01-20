from __future__ import annotations
from typing import Any, List, Union

# `prio` and `opt` are class properties.
# option `value` is a object property.
class Option:
    prio:int = 0 # option priority
    opt:str = ''
    value:str

    def __init__(self, val:Any=''):
        self.value = f'{val}'
    
    # to Arg
    def __str__(self):
        arg = []
        if(len(type(self).opt) > 0):
            arg.append(f'{type(self).opt}')
        if(len(self.value) > 0):
            arg.append(f'{self.value}')
        return ' '.join(f'{__}' for __ in arg)

# OptionSet is a list of Option
# 1. add options to OptionSet
# 2. convert OptionSet to Args
class OptionSet:
    __options:List[Option]

    def __init__(self):
        self.__options = []
    
    # to Args
    def __str__(self):
        return ' '.join(f'{option}' for option in self.__options)
    
    def addOption(self, option:Union[Option, str]):
        if(isinstance(option, (Option, str))):
            self.__options.append(option)
        else:
            print(f'{option} is a {type(option)}!')
    
    def clearOption(self):
        self.__options.clear()

# you can extend `Option` to override `opt` and `prio`, like this:
class __TestOption(Option):
    opt:str = '-test'

    def __init__(self, val:int):
        super().__init__(val)

def main():
    opt = __TestOption(666)
    print(opt)
    optset = OptionSet()
    optset.addOption(opt)
    optset.addOption(opt)
    print(optset)

if __name__ == '__main__':
    main()