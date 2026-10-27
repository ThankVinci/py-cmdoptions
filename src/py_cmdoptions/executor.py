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

    def shell(self, failedmsg:str = '', successmsg:str = '', shelltype:ShellType = ShellType.Run):
        return type(self)._shell(f'{self}', failedmsg, successmsg, self.env, shelltype)
    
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

    @classmethod
    def _shell(cls, cmd:str, failedmsg:str = '', successmsg:str = '', env:Dict[str,str]=os.environ.copy(), shelltype:ShellType = ShellType.Run)->Tuple[bool, Union[bytes, Any]]:
        ret = False
        data = b''
        if(shelltype is ShellType.Run):
            cproc = cls._run(cmd, env)
            ret = (cproc.returncode == 0)
            data = cproc.stdout
        elif(shelltype is ShellType.Process):
            cproc = cls._process(cmd, env)
            ret = (cproc.returncode == 0)
            data = cproc.stdout
        else:
            print(f'do not support ShellType:{shelltype}')
        if(not ret and len(failedmsg) > 0):
            print(f'{cls._shortcmd(cmd, -1)}, {ret}: {failedmsg}')
        if(ret and len(successmsg) > 0):
            print(f'{cls._shortcmd(cmd, -1)}, {ret}: {successmsg}')
        return (ret, data)

    @classmethod
    def _shortcmd(cls, cmd:str, maxlen:int=99)->str:
        if(len(cmd.encode()) < maxlen or maxlen == -1):
            return cmd
        head = cmd.encode()[:((maxlen-3)//2)].decode(errors='ignore')
        tail = cmd.encode()[-((maxlen-3)//2):].decode(errors='ignore')
        return f'{head}...{tail}'

def shell(cmd:str, failedmsg:str = '', successmsg:str = '', env:Dict[str,str]=os.environ.copy(), shelltype:ShellType = ShellType.Run)->Tuple[bool, Union[bytes, Any]]:
    return Executor._shell(cmd, failedmsg, successmsg, env, shelltype)

def main():
    exec = Executor()
    env = os.environ.copy()
    exec.setEnv(env)
    exec.addOption('666')
    exec.addOption(Option(777))
    print(exec.execute())
    print(exec.run().stdout)

    shell('echo 1', successmsg='success', failedmsg='failed')
    shell('ech 1', successmsg='success', failedmsg='failed')

if __name__ == '__main__':
    main()