#!/usr/bin/env python3
import sys
import platform

VERSION = "0.1.0"

""" sec-toolkit: Justin's security toolkit."""



def banner():
    return f"=== SECKit v{VERSION} === \n Justin's security toolkit"

def system_info():
    #print the OS, Python version, and hostname
    return f"{platform.system()} \n {platform.node()} \n  {platform.python_version()}"


def main():
    print(banner())
    if len(sys.argv) > 1 and sys.argv[1] == "info":
        print(system_info())

if __name__ == "__main__":
	main()
