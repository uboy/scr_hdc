# scr_hdc

## Description

Control your device over HDC (Huawei Device Control).

## Software Architecture

The software architecture involves using the Huawei Device Control (HDC) tool to send commands to a connected device. The script `scr_hdc.py` provides functions to interact with the device, such as controlling sound volume and navigating the home screen.

## Installation

1. **Prerequisites**:
   - Ensure you have HDC installed on your system.
   - Install Python (preferably version 3.x).
   - Install the required dependencies using `pip`. This can be done by running:

     ```bash
     pip install -r requirements.txt
     ```

2. **Starting HDC Server**:
   - If you are going to control a remote device connected to another host, start the HDC server on that host with:

     ```bash
     hdc -l 4 -s 0.0.0.0:8710 start
     ```

   - For local usage, ensure HDC is running locally.

3. **Local Usage**:
   - Connect your device via USB and enable debugging mode.
   - Ensure that HDC recognizes the connected device by running:

     ```bash
     hdc list targets
     ```

## Instructions

1. **Control Sound Volume**:
   - Increase sound volume (local usage):

     ```bash
     python scr_hdc.py sound_incr
     ```

   - Increase sound volume (remote usage with IP and port):

     ```bash
     python scr_hdc.py --device_addr 192.168.1.100:8710 sound_incr
     ```

   - Decrease sound volume (local usage):

     ```bash
     python scr_hdc.py sound_decr
     ```

   - Decrease sound volume (remote usage with IP and port):

     ```bash
     python scr_hdc.py --device_addr 192.168.1.100:8710 sound_decr
     ```

2. **Navigate Home Screen**:
   - Go to the home screen of the device (local usage):

     ```bash
     python scr_hdc.py go_home
     ```

   - Go to the home screen of the device (remote usage with IP and port):

     ```bash
     python scr_hdc.py --device_addr 192.168.1.100:8710 go_home
     ```

3. **Power Button Press**:
   - Simulate a power button press and tap at coordinates (800, 2560) (local usage):

     ```bash
     python scr_hdc.py power
     ```

   - Simulate a power button press and tap at coordinates (800, 2560) (remote usage with IP and port):

     ```bash
     python scr_hdc.py --device_addr 192.168.1.100:8710 power
     ```

4. **Get Device Type**:
   - Retrieve the type of the connected device (local usage):

     ```bash
     python scr_hdc.py get_devtype
     ```

   - Retrieve the type of the connected device (remote usage with IP and port):

     ```bash
     python scr_hdc.py --device_addr 192.168.1.100:8710 get_devtype
     ```

## Contribution

1. Fork the repository.
2. Create a `Feat_xxx` branch for your feature or bug fix.
3. Commit your code with meaningful commit messages.
4. Create a Pull Request to the main branch.
