from __future__ import annotations
from typing import Tuple, Union, Dict, Any
from pathlib import Path
import os

if __name__ == '__main__':
    import sys
    from os.path import dirname
    sys.path.append(dirname(dirname(dirname(__file__))))

from py_cmdoptions.executor import Executor, ShellType, shell

def echo(data:str, path:Union[Path, str])->bool:
    return shell(f'echo {data} > {path}', successmsg='successful', failedmsg='failed')[0]

def mkdir(path:Union[Path, str], failedmsg:str = '', successmsg:str = '')->bool:
    bRet = False
    path = Path(path)
    if(path.exists() and not path.is_dir()):
        print(f'{path} is a not a dirctory, could not mkdir!')
    else:
        if(not path.exists()):
            if(sys.platform == 'win32'):
                shell(f'mkdir {path}', successmsg=successmsg, failedmsg=failedmsg)
            else:
                shell(f'mkdir -p {path}', successmsg=successmsg, failedmsg=failedmsg)
        else:
            print(f'{path} dirctory exists!')
        if(path.is_dir()):
            bRet = True
        else:
            print(f'could not create {path} directory!')
    return bRet

def rm(path:Union[Path, str], failedmsg:str = '', successmsg:str = '')->bool:
    bRet = False
    path = Path(path)
    if(not path.exists()):
        print(f'{path} file not exists!')
        bRet = True
    else:
        if(path.is_file() or path.is_symlink()):
            if(sys.platform == 'win32'):
                shell(f'del /Q /F {path}', successmsg=successmsg, failedmsg=failedmsg)
            else:
                shell(f'rm -f {path}', successmsg=successmsg, failedmsg=failedmsg)
            if(not path.exists()):
                bRet = True
            else:
                print(f'could not remove {path} file!')
        else:
            print(f'{path} is not a file!')
    return bRet

def rmdir(path:Union[Path, str], failedmsg:str = '', successmsg:str = ''):
    bRet = False
    path = Path(path)
    if(not path.exists()):
        print(f'{path} directory not exists!')
        bRet = True
    else:
        if(path.is_dir()):
            if(sys.platform == 'win32'):
                shell(f'rd /Q /S {path}', successmsg=successmsg, failedmsg=failedmsg)
            else:
                shell(f'rmdir {path}', successmsg=successmsg, failedmsg=failedmsg)
            if(not path.exists()):
                bRet = True
            else:
                print(f'could not remove {path} directory!')
        else:
            print(f'{path} is not a directory!')
    return bRet

def link(src:Union[Path, str], dst:Union[Path, str], failedmsg:str = '', successmsg:str = ''):
    bRet = False
    src = Path(src)
    dst = Path(dst)
    if(not src.exists()):
        print(f'{src} not exists!')
    else:
        if(dst.is_file()):
            print(f'{dst} is a file!')
        else:
            if(sys.platform == 'win32'):
                # need admin access
                if(src.is_dir()):
                    shell(f'mklink /D {dst} {src}', successmsg=successmsg, failedmsg=failedmsg)
                else:
                    shell(f'mklink {dst} {src}', successmsg=successmsg, failedmsg=failedmsg)
            else:
                res = shell(f'ln -s {src} {dst}', successmsg=successmsg, failedmsg=failedmsg)
        if(dst.exists()):
            bRet = True
    return bRet

def main():
    ...

if __name__ == '__main__':
    main()