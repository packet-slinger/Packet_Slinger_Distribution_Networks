<a id="readme-top"></a>
<!-- PROJECT SHIELDS -->
<!--
*** https://www.markdownguide.org/basic-syntax/#reference-style-links
-->
[![project_license][license-shield]][license-url]
[![LinkedIn][linkedin-shield]][linkedin-url]
<!--[![YouTube][youtube-shield]][youtube-url]-->

<!--
Add Youtube URL once first video is uploaded

[![YouTube][youtube-shield]][youtube-url]
->

<!-- PROJECT LOGO -->
<br />
<div align="center">
  <a href="https://github.com/packet-slinger/Packet_Slinger_Distribution_Networks">
    <img src="Res/PSDN_Logo_White.jpeg" alt="Logo" width="500" height="500">
  </a>

<h3 align="center">Packet Slinger Distribution Networks</h3>

</div>



<!-- TABLE OF CONTENTS -->
<details>
  <summary>Table of Contents</summary>
  <ol>
    <li>
      <a href="#about-the-project">About The Project</a>
    </li>
    <li>
      <a href="#getting-started">Getting Started</a>
      <ul>
        <li><a href="#configuration-guides">Configuration Guides</a></li>
        <li><a href="#lab-files">Lab Files</a></li>
      </ul>
    </li>
    <li><a href="#roadmap">Roadmap</a></li>
    <li><a href="#license">License</a></li>
    <li><a href="#contact">Contact</a></li>
    <li><a href="#acknowledgements">Acknowledgements</a></li>
  </ol>
</details>



<!-- ABOUT THE PROJECT -->
## About The Project

This is an enterprise network deployment for the ficititious company known as Packet Slinger Distrubtion Networks (PSDN). This project provides a collection of both implementation guides and lab guides. The goal of this project is to build the fundamental skills of designing, implementing, and troubleshooting an enterprise network.


<p align="right">(<a href="#readme-top">back to top</a>)</p>



<!-- GETTING STARTED -->
## Getting Started

PSDN has specific network requirements, detailed in the [RFP Design Document](./Design_Documents/PSNetworks_RFP.md), that you should familiarize yourself with before starting.

Reference the <a href="#configuration-guides">Configuration Guides</a> for configuring each network start to finish. Use the <a href="#lab-files">Lab Files</a> to easily replicate the lab networks and intentionally break them to practice troubleshooting.


<!-- Configuration Guides -->
### 01 - Configuration Guides
The configuration guides walk you through the step-by-step procedure for building each piece of the network infrastructure.

The guides are organized in a sequential order each building off the tuvw890The configuration guides can be found below:
- [Branch Office](./Config_Guides/BranchOffice)

<!--Code Files-->
### 02 - Code
This is the code repository for all automation scripts used to efficiently manage the P.S.D.N. network.
Lab files are organized as follows:

```
├── 01-Global_Scripts       (Scripts used across the org)
│   └── automation_helper   (Collection of Helper modules)
└── 02-Ansible
    └── Branch_Office       (Ansible folder for Branch Office)
        ├── inventory       (Ansible inventory)
        └── playbooks       (Ansible playbooks)
        
├── 01-Global_Scripts       (Scripts used across the org)
│   ├── automation_helper   (Collection of Helper modules) 
└── 02-Ansible
    └── Branch_Office       (Ansible folder for each site)
        ├── ansible.cfg     (Ansible config for each site)
        ├── inventory       (Ansible inventory)
        └── playbooks       (Ansible playbooks)
```

<!-- Lab Files -->
### 03 - Lab Files

To easily replicate the labs, run the following in your terminal:
```sh
git clone https://github.com/packet-slinger/Packet_Slinger_Distribution_Networks.git
```

Open the lab of interest in [Packet Tracer](https://www.netacad.com/packet-tracer-download).

<p align="right">(<a href="#readme-top">back to top</a>)</p>


<!-- ROADMAP -->
## 04 - Roadmap

- [x] Design Scalable IP Scheme for PSDN's Office Structure
- [x] Build Basic Branch Office Network
  - [x] Implement network switch base configuration
  - [x] Configure switch VLANs according to the [RFP](./Design_Documents/PSNetworks_RFP.md)
  - [x] Implement VLAN port assignments
  - [x] Implement Router on a Stick
  - [x] Establish Internet Access
- [ ] Harden Branch Office Network
  - [ ] Implement link redundancy with Spanning Tree
  - [ ] Fully utilize link bandwidth with LACP
  - [ ] Optimize access ports with portfast and bpduguard
  - [ ] Protect network ports with 802.1X port security
- [ ] Build Regional Office Network

<p align="right">(<a href="#readme-top">back to top</a>)</p>


<!-- LICENSE -->
## License

Distributed under the GPL v3 license. See `LICENSE` for more information.

<p align="right">(<a href="#readme-top">back to top</a>)</p>



<!-- CONTACT -->
## Contact

Emory Lindsey - [@ThePacketSlinger](https://youtube.com/@ThePacketSlinger) - [LinkedIn](https://linkedin.com/in/emorylindsey)

Project Link: [Packet Slinger Distribution Networks](https://github.com/packet-slinger/Packet_Slinger_Distribution_Networks)

<p align="right">(<a href="#readme-top">back to top</a>)</p>


<!-- MARKDOWN LINKS & IMAGES -->
<!-- https://www.markdownguide.org/basic-syntax/#reference-style-links -->
[contributors-shield]: https://img.shields.io/github/contributors/packet-slinger/Packet_Slinger_Distribution_Networks.svg?style=for-the-badge
[contributors-url]: https://github.com/packet-slinger/Packet_Slinger_Distribution_Networks/graphs/contributors
[license-shield]: https://img.shields.io/github/license/packet-slinger/Packet_Slinger_Distribution_Networks.svg?style=for-the-badge
[license-url]: https://github.com/packet-slinger/Packet_Slinger_Distribution_Networks/blob/main/LICENSE
[linkedin-shield]: https://img.shields.io/badge/-LinkedIn-black.svg?style=for-the-badge&logo=linkedin&colorB=555
[linkedin-url]: https://linkedin.com/in/emorylindsey
[youtube-shield]: https://img.shields.io/badge/-YouTube-black.svg?style=for-the-badge&logo=linkedin&colorB=555
[youtube-url]: https://youtube.com/@ThePacketSlinger
[product-screenshot]: images/screenshot.png
