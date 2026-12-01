# NegPy Screenlight bridge for macOS

A small Python server that lets NegPy use a MacBook screen as an RGB backlight. NegPy sends color commands to a virtual serial port, and the server shows that color in a browser. For a Sony A6000, use NegPy's built-in USB capture. The server runs on the Python standard library, and the screen takes the place of the physical Scanlight.

The bridge is an independent experiment that runs alongside NegPy. It identifies itself as an RGB-only Scanlight v2/v3 and uses the same packet format and commands as NegPy's Scanlight driver (`SET_COLOR`, `GET_FW_VERSION`). It approximates white with equal red, green and blue values.

## Start

1. Quit NegPy and toneScan before the first run. Leave the camera connected in PC Remote mode so NegPy can take control when it starts.
2. In Terminal, `cd` to the extracted folder and run the command below.

   ```bash
   python3 screenlight_bridge.py --configure-negpy
   ```

   The script creates a macOS virtual serial port such as `/dev/ttys003`. It makes a timestamped backup of `~/Documents/NegPy/settings.db` and updates just `scanlight_settings.port`. If your NegPy data folder is elsewhere, pass `--db /path/to/settings.db`.

3. Open http://127.0.0.1:8765/ on the screen you're using for light. Double-click the page to make it full screen. It starts black and changes color when NegPy sends an RGB command. Set a fixed brightness and turn off True Tone, Night Shift, automatic brightness, screen sleep and any other color adaptation.
4. Leave the script running and open **Scan → Camera** in NegPy. The light should appear as Scanlight v2/v3. Choose a *Trichrome* preset, keep shutter release on USB and test the red, green and blue settings before scanning film.

macOS may assign a different `/dev/ttys...` path each time the server starts. Quit NegPy before repeating step 2 so it picks up the new port when you reopen it.

## Limitations

- The browser uses sRGB. Its colors can give different results from the narrowband 450/530/660 nm LEDs in a Scanlight. Set the brightness and exposure so your RAW captures avoid clipping.
- The bridge supports RGB only. Infrared and the hardware shutter pulse used by `Blend` cable mode are unavailable. Use Trichrome captures with the camera on USB.
- The browser receives changes through EventSource and sends no confirmation that the screen has updated. The setup relies on NegPy's light settling delay. Keep the browser in the foreground on the lighting display.
- NegPy controls the camera and waits for the capture to finish. Handle Sony/PTP busy errors in the camera connection.
- The server listens on `127.0.0.1` by default. Setting `--host 0.0.0.0` makes it reachable on the LAN without authentication.

## How it connects

`NegPy Scanlight driver` --serial over a pseudo-TTY--> `screenlight_bridge.py` --SSE over HTTP--> `fullscreen browser`.

For the application settings, see `negpy/infrastructure/capture/settings.py`, `lights.py`, `scanlight.py` and `protocol.py` in the [NegPy source](https://github.com/marcinz606/NegPy).
