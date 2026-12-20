#!/usr/bin/env/python3
# This Python file uses the following encoding:utf-8

# ===== #
#   
# ▀█████████▄     ▄████████         Websites: HackingPassion.com
#   ███    ███   ███    ███         Author: Jolanda de Koff aka Bulls Eye
#   ███    ███   ███    █▀          GitHub: https://github.com/BullsEye0
#  ▄███▄▄▄██▀   ▄███▄▄▄             linkedin: https://www.linkedin.com/in/jolandadekoff
# ▀▀███▀▀▀██▄  ▀▀███▀▀▀             Facebook Group: https://www.facebook.com/groups/hack.passion/
#   ███    ██▄   ███    █▄          Facebook: https://www.facebook.com/ethical.hack.group
#   ███    ███   ███    ███         Twitter: https://twitter.com/bulls__eye
# ▄█████████▀    ██████████         LBRY: https://lbry.tv/$/invite/@hackingpassion:9
# 
#          Bulls Eye..!
# ===== #

# DNS Changer Eye Created Oktober 2023

# Copyright (c) 2023 Jolanda de Koff. HackingPassion.com

########################################################################

# A notice to all nerds and n00bs...
# If you will copy the developer's work it will not make you a hacker..!
# Respect all developers, we doing this because it's fun...

########################################################################

import os
import random
import time

print(""" \033[1;34m
                                                                                             
ooo.   o    o .oPYo.   .oPYo. 8                                         .oPYo.               
8  `8. 8b   8 8        8    8 8                                         8.                   
8   `8 8`b  8 `Yooo.   8      8oPYo. .oPYo. odYo. .oPYo. .oPYo. oPYo.   `boo   o    o .oPYo. 
8    8 8 `b 8     `8   8      8    8 .oooo8 8' `8 8    8 8oooo8 8  `'   .P     8    8 8oooo8 
8   .P 8  `b8      8   8    8 8    8 8    8 8   8 8    8 8.     8       8      8    8 8.     
8ooo'  8   `8 `YooP'   `YooP' 8    8 `YooP8 8   8 `YooP8 `Yooo' 8       `YooP' `YooP8 `Yooo' 
.....::..:::..:.....::::.....:..:::..:.....:..::..:....8 :.....:..:::::::.....::....8 :.....:
::::::::::::::::::::::::::::::::::::::::::::::::::::ooP'.::::::::::::::::::::::::ooP'.:::::::
::::::::::::::::::::::::::::::::::::::::::::::::::::...::::::::::::::::::::::::::...:::::::::

            \033[1;m
        \033[34mDNS Changer Eye \033[0m
        \033[34mAuthor: Jolanda de Koff aka Bulls Eye \033[0m
        \033[34mGithub:  https://github.com/BullsEye0 \033[0m
        \033[34mWebsite: https://hackingpassion.com \033[0m
        \033[34mPatreon: https://www.patreon.com/jolandadekoff \033[0m

              Hi there, Shall we play a game..? 😃 
              
              """)

dns_servers = [
    "1.1.1.1", "1.0.0.1",                # Cloudflare
    "9.9.9.9", "149.112.112.112",        # Quad9
    "208.67.222.222", "208.67.220.220",  # OpenDNS
    "64.6.64.6", "64.6.65.6",            # Verisign
    "185.228.168.9", "185.228.169.9",    # CleanBrowsing
    "77.88.8.8", "77.88.8.1",            # Yandex
    "77.88.8.88", "77.88.8.2",           # Yandex Safe
    "77.88.8.7", "77.88.8.3",            # Yandex Family
    "94.140.14.14", "94.140.15.15",      # AdGuard
    "156.154.70.1", "156.154.71.1",      # UltraDNS
    "195.46.39.39", "195.46.39.40",      # SafeDNS
    "216.146.35.35", "216.146.36.36",    # Dyn
    "74.82.42.42",                       # Hurricane Electric
    "84.200.69.80", "84.200.70.40",      # DNS.WATCH
    "8.26.56.26", "8.20.247.20",         # Comodo Secure DNS
    "81.3.27.54",                        # Lightning Wire Labs
    "209.244.0.3", "209.244.0.4",        # Level3
    "101.101.101.101", "101.102.103.104" # Quad101
]

def change_dns():
    while True:
        new_dns1, new_dns2 = random.sample(dns_servers, 2)
        os.system(f"echo 'nameserver {new_dns1}\nnameserver {new_dns2}' | sudo tee /etc/resolv.conf")
        time.sleep(300)  # Change DNS every 5 minutes

if __name__ == "__main__":
    change_dns()
