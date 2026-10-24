from __future__ import annotations
from typing import Tuple, Union, Dict, Any
from os.path import dirname
from enum import IntEnum
import os, subprocess

if __name__ == '__main__':
    import sys
    from os.path import dirname
    sys.path.append(dirname(dirname(__file__))) # append './../' to sys.path

from py_cmdoptions.option import Option, OptionSet

class ShellType(IntEnum):
    Run = 0
    Process = 1

class Executor:
    cmd:str = 'echo'
    options:OptionSet

    def __init__(self):
        self.options = OptionSet()
        self.env = os.environ.copy()

    def __str__(self):
        return type(self).getCommand(self.options)
    
    def setEnv(self, env:Dict[str,str]):
        self.env = env
    
    def addOption(self, option:Union[Option, str])->Executor:
        self.options.addOption(option)
        return self

    def addOptions(self, options:Tuple[Union[Option, str]])->Executor:
        for option in options:
            self.addOption(option)
        return self
    
    def clearOptions(self):
        self.options.clearOptions()
    
    def execute(self):
        return type(self)._execute(f'{self}', self.env)
    
    def run(self):
        return type(self)._run(f'{self}', self.env)
    
    def process(self):
        return type(self)._process(f'{self}', self.env)

    def shell(self, shelltype:ShellType = ShellType.Run):
        retcode = False
        data = b''
        if(shelltype is ShellType.Run):
            cproc = self.run()
            retcode = (cproc.returncode == 0)
            data = cproc.stdout
        elif(shelltype is ShellType.Process):
            cproc = self.process()
            retcode = (cproc.returncode == 0)
            data = cproc.stdout
        else:
            print(f'do not support ShellType:{shelltype}')
        return (retcode, data)
    
    @classmethod
    def getCommand(cls, options:OptionSet)->str:
        cmd = []
        args = f'{options}'
        if(len(cls.cmd) > 0):
            cmd.append(cls.cmd)
        if(len(args) > 0):
            cmd.append(args)
        return ' '.join(f'{__}' for __ in cmd)
    
    @classmethod
    def _execute(cls, cmd:str, env:Dict[str,str]=os.environ.copy())->int:
        res = subprocess.run(cmd, shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env)
        return res.returncode

    @classmethod
    def _run(cls, cmd:str, env:Dict[str,str]=os.environ.copy())->subprocess.CompletedProcess:
        res = subprocess.run(cmd, shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env)
        return res

    @classmethod
    def _process(cls, cmd:str, env:Dict[str,str]=os.environ.copy())->subprocess.Popen[bytes]:
        proc = subprocess.Popen(cmd, shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env)
        return proc

def shell(cmd:str, env:Dict[str,str]=os.environ.copy(), shelltype:ShellType = ShellType.Run)->Tuple[bool, Union[bytes, Any]]:
    retcode = False
    data = b''
    if(shelltype is ShellType.Run):
        cproc = Executor._run(cmd, env)
        retcode = (cproc.returncode == 0)
        data = cproc.stdout
    elif(shelltype is ShellType.Process):
        cproc = Executor._process(cmd, env)
        retcode = (cproc.returncode == 0)
        data = cproc.stdout
    else:
        print(f'do not support ShellType:{shelltype}')
    return (retcode, data)

def main():
    exec = Executor()
    env = os.environ.copy()
    exec.setEnv(env)
    exec.addOption('666')
    exec.addOption(Option(777))
    print(exec.execute())
    print(exec.run().stdout)

    print(shell('echo 1'))
    print(shell('ech 1'))

if __name__ == '__main__':
    main()