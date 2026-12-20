# DNS Changer Eye

## Description
This Python script aims to enhance your online privacy and security by automatically rotating your DNS settings at a set interval (default is every 5 minutes). The script uses a pre-defined list of reputable DNS servers. The full article explaining the importance of DNS in ethical hacking can be found at [HackingPassion.com](https://hackingpassion.com/why-your-dns-settings-could-make-or-break-your-hacking-career/).

## Why is this Important?
Understanding and tweaking your DNS settings is crucial in the realm of ethical hacking. For a detailed guide on why DNS settings are so important, check out this comprehensive article on [HackingPassion.com](https://hackingpassion.com/why-your-dns-settings-could-make-or-break-your-hacking-career/).

![DNS Changer Eye](images/logo-dns-changer-eye.png)

****

## Features
- Automatically rotates DNS settings
- Utilizes a list of 34 reputable DNS servers
- Enhances online privacy and security

****

## Requirements
- Python 3.x
- Linux OS (specifically designed for Parrot OS)

****

## Installation Steps:

1. **Clone the repository:**
```bash
git clone https://github.com/BullsEye0/DNS_Changer_Eye.git
cd DNS_Changer_Eye
```

2. **Create a virtual environment (recommended):**
```bash
python3 -m venv venv
source venv/bin/activate
```

****

## How to use DNS Changer Eye
```bash
python3 DNS_Changer_Eye.py
```

****

## Manual Verification
Open a new terminal and run:
```bash
cat /etc/resolv.conf
```
This will show you the current DNS settings.

****

## Monitoring
Use network monitoring tools like Wireshark to confirm DNS queries are being sent to the correct servers.

****

## List of DNS Servers
The script includes the following DNS servers:
- Cloudflare: 1.1.1.1, 1.0.0.1
- Quad9: 9.9.9.9, 149.112.112.112
- OpenDNS: 208.67.222.222, 208.67.220.220
- Verisign: 64.6.64.6, 64.6.65.6
- CleanBrowsing: 185.228.168.9, 185.228.169.9
- Yandex: 77.88.8.8, 77.88.8.1
- Yandex Safe: 77.88.8.88, 77.88.8.2
- Yandex Family: 77.88.8.7, 77.88.8.3
- AdGuard: 94.140.14.14, 94.140.15.15
- UltraDNS: 156.154.70.1, 156.154.71.1
- SafeDNS: 195.46.39.39, 195.46.39.40
- Dyn: 216.146.35.35, 216.146.36.36
- Hurricane Electric: 74.82.42.42
- DNS.WATCH: 84.200.69.80, 84.200.70.40
- Comodo Secure DNS: 8.26.56.26, 8.20.247.20
- Lightning Wire Labs: 81.3.27.54
- Level3: 209.244.0.3, 209.244.0.4
- Quad101: 101.101.101.101, 101.102.103.104

****

## The book

DNS Changer Eye is by Jolanda de Koff, the author of The Hacking Book: Think Like a Hacker. An Eye-Opening, Hands-On Guide to Ethical Hacking and Penetration Testing.

<a href="https://link.amazon/B0eAVADTC"><img src="images/the-hacking-book.jpg" alt="The Hacking Book by Jolanda de Koff" width="260"></a>

Get the book on Amazon: [link.amazon/B0eAVADTC](https://link.amazon/B0eAVADTC)
(Paid Link)

****

# Contact the coder
Social Networks - Connect

* Website [HackingPassion.com](https://hackingpassion.com)

* [linkedin](https://www.linkedin.com/in/jolandadekoff/)

* [Youtube](https://www.youtube.com/@HackingPassion)

* [Facebook Page](https://www.facebook.com/ethical.hack.group/)

* [Facebook Group](https://www.facebook.com/groups/ethical.hack.group/)

* Email: [info@hackingpassion.com](mailto:info@hackingpassion.com)


***

## 💻 Support this project

If you find this tool useful, consider supporting my work:  
[❤️ Sponsor BullsEye](https://github.com/sponsors/BullsEye0)

Get the full hands-on course:  
**[Ethical Hacking Complete Course – Zero to Expert](https://www.udemy.com/course/ethical-hacking-complete-course-zero-to-expert/?couponCode=DECEMBER2026)**

(supports me directly as your instructor!)

Professional penetration testing. Zero to Expert.  
✅ Kali Linux + Parrot OS  
✅ Real-world hacking scenarios  
✅ All major tools & techniques  
✅ Beginner-friendly  

HACKING IS NOT A HOBBY, BUT A WAY OF LIFE 🎯

***

## Donate

I have developed DNS Changer Eye because I am passionate about this. 
Donations are one of the many ways to support what I do.

[Donate](https://hackingpassion.com/donate/)

[![Donate](https://img.shields.io/badge/Donate-PayPal-green.svg)](https://www.paypal.com/cgi-bin/webscr?cmd=_s-xclick&hosted_button_id=R96YN2PUS8V8W)
