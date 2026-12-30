![Rewise Air in grey and black](https://raw.githubusercontent.com/lucaregianini/rewise-home-assistant/main/images/hero.png)

# Rewise for Home Assistant

**Control your air conditioner from Home Assistant with [Rewise Air](https://rewisehome.com), a small device that controls the AC by infrared.** Everything stays on your home network, with no cloud service.

## What you get

- Main air conditioner: power, auto/cool/heat/dry/fan modes, target temperature (17–30 °C), and fan speed.
- Room temperature and humidity sensors.
- The AC extras on your control page in the Rewise app (turbo, display light…): switches when Rewise Air knows their state, buttons when each press toggles the AC. Codes from the Android app include every extra your AC profile supports.
- A climate entity for each additional AC configured in the app.
- Buttons for learned TVs, lights, and other remotes associated with this Rewise Air, and for buttons taught on the main AC's control page in the Rewise iPhone app (named "AC …").
- Firmware and Wi-Fi signal diagnostics, disabled by default.

## What you need

A Rewise Air (A2 or A3) set up in the Rewise app, Home Assistant 2025.2 or later. On Home Assistant 2026.11 or later you install it from the built-in Marketplace; on older versions you need HACS. Home Assistant and Rewise Air must be able to reach each other on your network. Automated tests run on Home Assistant 2026.10.4; 2025.2 is the first version with every Home Assistant feature this integration uses, but it has not been run on it.

## Install

### Home Assistant 2026.11 or later (Marketplace)

1. Open Settings → **Marketplace**.
2. Select **Add from link** (top right), paste `https://github.com/lucaregianini/rewise-home-assistant`, and select **Add**. If you're asked for a type, choose **Integration**.
3. Search for **Rewise** and install it.

Home Assistant then opens the Rewise setup straight away. No restart is needed.

### Older versions (HACS)

1. Open HACS → ⋮ → Custom repositories.
2. Add `https://github.com/lucaregianini/rewise-home-assistant`, category **Integration**.
3. Find **Rewise**, download it, and restart Home Assistant.

## Add your Rewise Air

1. Start the setup: it opens by itself after a Marketplace install. Otherwise go to Settings → Devices & services and either select **Add** on the Rewise Air under **Discovered**, or select **Add integration** → **Rewise**.
2. Rewise looks for your Rewise Air on the network. Choose it from the list.
3. In the Rewise app, open your Rewise Air → Settings → Home Assistant → **Copy Code**.
4. Paste the code into Home Assistant.

If your Rewise Air isn't found, choose **Enter IP address or hostname instead** (or you'll be taken there automatically) and enter its address from your router together with the connection code. Use a bare address, without `http://` or a path. Restarting Home Assistant also lets it rediscover the device in the background.

Rewise Air A2 and A3 run the same firmware, so the integration works the same on both. Tested on a real Rewise Air A2 with Home Assistant 2026.10. You need a Rewise app version with Rewise Air → Settings → Home Assistant.

## Good to know

IR is one-way. Home Assistant shows what Rewise Air last sent or heard from the remote. Supported original-remote presses are polled within 30 seconds; reception depends on the configured protocol and whether Rewise Air hears the remote.

The second AC's state is assumed: Home Assistant remembers its last successful command across restarts, but cannot detect changes made with that AC's physical remote.

Everything stays on your network. Commands are serialized at least 1.1 seconds apart. A busy response is retried once after 1.2 seconds. A change of main AC profile reloads the integration to update its extra controls.

## After a factory reset or new buttons

After resetting and setting up the same Rewise Air again, copy a new code. Home Assistant asks you to reauthenticate when the old password stops working.

After changing the extras on your control page, or adding, removing, or renaming learned buttons or another AC in the app (the iPhone app shows **Update code** when this is needed), use **Reconfigure** on the Rewise integration and paste a fresh code. The code is a snapshot, not a live sync of your app configuration. Reconfiguration removes controls that are no longer present and preserves your custom names for retained entities.

## Troubleshooting

**Not discovered:** mDNS may be blocked across VLANs or guest networks. Allow the discovery traffic or use manual setup, and allow Home Assistant to reach the Rewise Air on TCP port 80.

**Invalid code:** copy the complete `RWHA1.` code again. Do not paste only the shortened preview shown on screen.

**Wrong device:** use the code from the Rewise Air you are configuring.

**Cannot connect:** check power, network routing, and the address. Your phone's ability to use cloud control does not establish that Home Assistant can reach the Rewise Air locally.

**Busy:** wait a moment. Learning or another controller may be using the transmitter.

**Unavailable temperature or humidity:** the device may not have a sensor reading yet. Null readings remain unknown rather than being shown as zero.

## Privacy

No cloud service is used by this integration. The connection code contains the device password; compression is not encryption. Treat it like a password. Anyone on your Wi-Fi with it can control this Rewise Air. Local HTTP traffic is not encrypted, so use a trusted network.

Home Assistant stores the code in its configuration. Keep configuration files and backups private. Diagnostics omit the encoded code and redact its password, username, learned IR payloads, and sensitive network fields. Never include a real code in an issue or log.

## Support

[support@rewisehome.com](mailto:support@rewisehome.com) · [Report an integration issue](https://github.com/lucaregianini/rewise-home-assistant/issues)
