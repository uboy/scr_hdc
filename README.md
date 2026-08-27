# scr_hdc

Screen mirroring and remote control for HarmonyOS / OpenHarmony devices over HDC — roughly
what `scrcpy` does for Android, but built on the HDC (HarmonyOS Device Connector) toolchain.

The script repeatedly grabs a screenshot from the device, shows it in an OpenCV window, and
translates your mouse and keyboard input in that window back into `uinput` events on the
device. Works with a locally connected device or with one attached to another host over the
network.

## Features

- Live view of the device screen in a desktop window, scaled to 60% of the device resolution
  (`scale_factor` in the script).
- **Left click** — tap on the device at that point.
- **Left click and drag** — swipe; holding longer than 0.5 s sends a slow drag instead of a
  fast flick, which is what long-press-and-move gestures need.
- **Right click** — tap with a longer press.
- **Keyboard in the window**: `+` volume up, `-` volume down, `h` home screen, `q` quit.
- Screen resolution is detected automatically from a full-size screenshot, so the window
  matches the device without per-model configuration.
- Device model (`WGR` / `NOH` / `OCE`) is read from the device and shown in the window title.
- Wakes the device on start and locks it again on exit.

## Requirements

- HDC installed and on `PATH`.
- Python 3 with OpenCV:

  ```bash
  pip install -r requirements.txt
  ```

- The device connected over USB with debugging enabled, or reachable through an HDC server on
  another host.

Check that the device is visible:

```bash
hdc list targets
```

For a device attached to another machine, start an HDC server there first:

```bash
hdc -l 4 -s 0.0.0.0:8710 start
```

## Usage

The script has a single mode: it opens the mirroring window. There are no subcommands.

```bash
# device connected to this machine
python scr_hdc.py

# device attached to another host running an HDC server
python scr_hdc.py --device_addr 192.168.1.100:8710
```

| Argument | Meaning |
|---|---|
| `--device_addr` | `ip:port` of a remote HDC server; default port is 8710. Omit for a local device. |

Everything else is done inside the window with the mouse and the keys listed above.

## `snapshot_patched/`

The stock `snapshot_display` binary on some builds refuses to write into the path this script
uses. `snapshot_patched/` holds a patch and a prepacked archive that work around it. The
script also runs `setenforce Permissive` on start so the screenshot can be written to tmpfs —
that lowers SELinux enforcement on the device for the session, so use it on development
devices only.

## Limitations

- Frame rate is limited by how fast HDC can take and transfer a screenshot; this is a control
  tool, not a way to watch video.
- No audio, no text input, no clipboard.
- Not updated since late 2024; newer HarmonyOS builds may have changed `snapshot_display` or
  `uinput` behaviour.

## License

GPL-3.0, see `LICENSE`. HDC is a Huawei tool and is not part of this repository.
