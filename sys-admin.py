import os
import subprocess

os.system("ls -R")
subprocess.run(["ls","-l","insulin"])

command="uname"
commandArgument = "-a"
print(f'Gathering system info with command: {command} {commandArgument}')
subprocess.run([command, commandArgument])

command="ps"
commandArgument="-x"
print(f'Gathering active process information with command: {command} {commandArgument}')
subprocess.run([command,commandArgument])