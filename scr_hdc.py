#!/usr/bin/env python3
# key events from
# https://gitee.com/openharmony/multimodalinput_input/blob/master/frameworks/proxy/events/src/key_event.cpp

import cv2
import time
import subprocess
import argparse


# Parse command-line arguments
parser = argparse.ArgumentParser(description='Control your device over HDC.')
parser.add_argument('--device_addr', type=str, help='IP and port of the remote device (format: ip:port), default port is 8710')
args = parser.parse_args()

# Define hdc command prefix based on device_addr
hdc_command_prefix = f'hdc -s {args.device_addr}' if args.device_addr else 'hdc'

def cmd(cmd_str):
    proc = subprocess.Popen(
        cmd_str.split(' '),
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        shell=True,
    )
    stdout, stderr = proc.communicate()
    return stdout


def cmd_async(cmd_str):
    subprocess.Popen(
        cmd_str.split(' '),
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        shell=True,
    )


def sound_incr():
    cmd_str = f'{hdc_command_prefix} shell uinput -K -d 16 -i 10 -u 16'
    cmd_async(cmd_str)
    print(cmd_str)


def sound_decr():
    cmd_str = f'{hdc_command_prefix} shell uinput -K -d 17 -i 10 -u 17'
    cmd_async(cmd_str)
    print(cmd_str)


def go_home():
    cmd_str = f'{hdc_command_prefix} shell uinput -K -d 2 -u 2'
    cmd_async(cmd_str)
    print(cmd_str)


def power():
    cmd_str = f'{hdc_command_prefix} shell uinput -K -d 18 -u 18'
    cmd(cmd_str)
    cmd_str = f'{hdc_command_prefix} shell uinput -T -m 800 2560 800 500'
    cmd(cmd_str)
    print(cmd_str)


def get_devtype():
    cmd_str = f'{hdc_command_prefix} shell param get const.build.product'
    dev_type = cmd(cmd_str).decode("utf-8").strip()
    print(dev_type)
    return dev_type


def screenshot(img_name, width, height):
    cmd(f'{hdc_command_prefix} shell snapshot_display -f {img_device_path}{img_name} -w {width} -h {height}')
    cmd(f'{hdc_command_prefix} file recv {img_device_path}{img_name}')


def onmouse(event, x, y, flags, param):
    global pos_start, pos_end, time_start, time_end

    x = int(x / scale_factor)
    y = int(y / scale_factor)

    if event == cv2.EVENT_RBUTTONDOWN:
        cmd_str = f'{hdc_command_prefix} shell uinput -T -c {x} {y} 10'
        cmd_async(cmd_str)
        print(cmd_str)
    elif event == cv2.EVENT_LBUTTONDOWN:
        pos_start = (x, y)
        time_start = time.time()
    elif event == cv2.EVENT_LBUTTONUP:
        pos_end = (x, y)
        time_end = time.time()
        if time_end - time_start > 0.5:
            cmd_str = f'{hdc_command_prefix} shell uinput -T -g {pos_start[0]} {pos_start[1]} {pos_end[0]} {pos_end[1]} 500 1000'
        else:
            cmd_str = f'{hdc_command_prefix} shell uinput -T -g {pos_start[0]} {pos_start[1]} {pos_end[0]} {pos_end[1]} 50'
        cmd_async(cmd_str)
        print(cmd_str)


if __name__ == '__main__':
    pos_start = None
    pos_end = None
    img_name = f'screen.jpeg'  # screenshot filename
    img_device_path = '/mnt/data/'
    scale_factor = 0.6  # scale ration relative to screen resolution of device
    dev_type = get_devtype()  # device type (WGR/NOH/OCE)
    power()
    cmd(f'{hdc_command_prefix} setenforce Permissive') # allow to write screenshot to tmpfs

    # get display resolution through screenshot
    cmd(f'{hdc_command_prefix} shell snapshot_display -f {img_device_path}{img_name}') # screenshot with full size
    cmd(f'{hdc_command_prefix} file recv {img_device_path}{img_name}')
    img = cv2.imread(img_name)
    device_screen_dimensions = img.shape
    height = device_screen_dimensions[0] # 0 - returns height, 1 - returns width
    width = device_screen_dimensions[1]
    # if dev_type == 'WGR':
    #     width = 2560
    #     height = 1600
    # elif dev_type == 'NOAH' or dev_type == 'NOH':
    #     width = 1344
    #     height = 1600
    # elif dev_type == 'OCE' or dev_type == 'OCEAN':
    #     width = 1080
    #     height = 2376
    # elif dev_type == 'default':
    #     width = 720
    #     height = 1280
    # else:
    #     width = 2560
    #     height = 1600

    width = int(width * scale_factor)
    height = int(height * scale_factor)

    cv2_winname = f'ScreenCapture {hdc_command_prefix} {dev_type}'
    cv2.namedWindow(cv2_winname)
    screenshot(img_name, width, height)
    img = cv2.imread(img_name)
    cv2.imshow(cv2_winname, img)
    cv2.setMouseCallback(cv2_winname, onmouse)
    print("Press 'q' for Exit, '+' for Volume UP, '-' for Volume Down")

    while True:
        screenshot(img_name, width, height)
        img = cv2.imread(img_name)
        cv2.imshow(cv2_winname, img)
        key = cv2.waitKey(1)
        if key == ord('q'):
            break
        elif key == ord('+'):
            sound_incr()
        elif key == ord('-'):
            sound_decr()
        elif key == ord('h'):
            go_home()

    cv2.destroyAllWindows()
    power()
