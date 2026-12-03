#!/usr/bin/env python3
import sys
import platform

VERSION = "0.1.0"

""" sec-toolkit: Justin's security toolkit."""



def banner():
    message = "=== SECKit v0.1 === \n Justin's security toolkit"
    print(message)

def system_info():
    #print the OS, Python version, and hostname
    info = print(platform.system() + "\n" + platform.node()+ "\n" + platform.python_version())
    print(info)


def main():
    if len(sys.argv) > 1:
        banner()
        system_info()
    else:
        banner()

if __name__ == "__main__":
	main()
