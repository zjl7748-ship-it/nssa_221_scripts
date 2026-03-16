#!/usr/bin/env python3

# Name: Zach Lukas
# Date: Feb 6 2026

import subprocess
import os
import sys

# to prevent all the old printed stuff from overstaying its welcome
def clear_screen():
    os.system("clear")

def get_default_gateway():
    try:
        result = subprocess.run( # run the " ip r " command to grab the default gateway
            ["ip", "r"],
            capture_output=True,
            text=True,
            check=True
        )
        for line in result.stdout.splitlines(): # read each line from the output of the "ip r" command, line by line.
            if line.startswith("default"): # the line starting with "default" is the one that gives us the default gateway.
                return line.split()[2] # we're grabbing "word" 3 on the line, which is the default gateway address.
        return None
    except subprocess.CalledProcessError: # error handling
        return None

# passing in a description string as well so we don't have to write an extra print call for every ping.
def ping_host(host, description):
    print(f"\nTesting {description} ({host})...\n")
    result = subprocess.run(
        ["ping", "-c", "4", host],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )

    if result.returncode == 0:
        print("SUCCESS: Connectivity confirmed.\n")
    else:
        print("FAILURE: Unable to reach the destination.\n")

# the user menu displaying choices
def display_menu():
    print("Network Connectivity Test Menu")
    print("--------------------------------")
    print("1. Display the default gateway")
    print("2. Test Local Connectivity")
    print("3. Test Remote Connectivity")
    print("4. Test DNS Resolution")
    print("5. Exit\n")

def main():
    clear_screen()

    #loop until told otherwise through the "sys.exit(0) line."
    while True:
        display_menu()
        choice = input("Select an option (1-5): ").strip()

        if choice == "1":
            gateway = get_default_gateway()
            if gateway:
                print(f"\nDefault Gateway: {gateway}\n")
            else:
                print("\nERROR: Unable to determine the default gateway.\n")

        elif choice == "2":
            gateway = get_default_gateway()
            if gateway:
                ping_host(gateway, "Default Gateway")
            else:
                print("\nERROR: Cannot test local connectivity without a gateway.\n")

        elif choice == "3":
            ping_host("129.21.3.17", "Remote Host")

        elif choice == "4":
            ping_host("www.google.com", "DNS Resolution Test")

        elif choice == "5":
            print("\nExiting network test. Goodbye.\n")
            # exiting, so we exit the program.
            sys.exit(0)

        # handling bad input
        else:
            print("\nINVALID SELECTION: Please enter a number between 1 and 5.\n")

        # regardless of input, the "press enter to continue" text is displayed afterwards, so you can get back to the choice menu with a clean slate.
        input("Press Enter to continue...")
        clear_screen()

if __name__ == "__main__":
    main()
