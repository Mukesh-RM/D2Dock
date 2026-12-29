# D2Dock

A GNOME Shell extension — **fork of [Dash2Dock Animated](https://github.com/icedman/dash2dock-lite) by [icedman](https://github.com/icedman)**, maintained by [Mukesh-RM](https://github.com/Mukesh-RM).

> **About this fork**
> - Upstream `Dash2Dock Animated` (GPL-3.0) stops at GNOME Shell 50 (`v50.1`). This fork carries the upstream `g51` work forward and adds the GNOME 51 fixes needed on **Fedora 45 / GNOME Shell 51.2**.
> - Same license: **GPL-3.0** (`LICENSE` unchanged). Original code © icedman; fork changes © Mukesh-RM.
> - The `main`/`g51` branches keep the original UUID `dash2dock-lite@icedman.github.com` so it is a drop-in replacement for existing installs (your settings survive).
> - The `ego` branch builds the same code under its own UUID `d2dock@mukesh-rm.github.io` for submission to extensions.gnome.org (forks must have a unique name + UUID there).
> - Full upstream git history, branches and tags (`v50.0`, `v50.1`, `g45`, `g44`) are preserved in this repository.
> - The GNOME 51 fixes in `v51.0` were prepared with AI assistance (Hermes/Casey) and verified statically with the repo's own checks (`node --check`, ESLint, `tools/check-settings.py`); runtime testing is done on Fedora 45 / GNOME Shell 51.2.

![Screen Shot](https://raw.githubusercontent.com/icedman/dash2dock-lite/main/screenshots/Screenshot%20from%202024-03-19%2015-31-27.png)

### Notice

* Supports GNOME 45, 46, 47, 48, 49, 50, **51**
* Older versions are largely unsupported
* Upstream project (issues/feature work on the original): https://github.com/icedman/dash2dock-lite

### Features

* Multi-monitor support (new!)
* Dash docked at the desktop
* Animated dock icons
* Resize icons
* Autohide/intellihide
* Dock positions: bottom, top, left, right
* Scroll wheel to cycle windows
* Click to maximize/minimize windows
* Style top panel
* Panel mode
* Show/Hide Apps icon
* Analog clock
* Dynamic calendar
* Dynamic trash icon
* Mounted devices
* Downloads icon with fan animation (new!)
* Icon color effects (Tint, Monochrome)
* Custom icons

### Third-Party Compatibility

* [Compiz Magic Lamp Animation](https://github.com/PR3SIDENT/gnome-shell-extension-compiz-alike-magic-lamp-effect)
* [Blur my Shell](https://github.com/aunetx/blur-my-shell)

### Prerequisites

* GNOME Shell (version 42+)

### Installation

#### Quick Install (Recommended)

Run the one-line installer in your terminal. It automatically detects your GNOME Shell version, presents compatible releases, downloads, installs, and offers to enable the extension:

```bash
bash <(curl -sSL https://raw.githubusercontent.com/Mukesh-RM/D2Dock/g51/install.sh)
```
or

```bash
curl -sSL https://raw.githubusercontent.com/Mukesh-RM/D2Dock/g51/install.sh | bash
```

---

#### Manual Installation from Source

1. Clone this repository:
   ```bash
   git clone https://github.com/Mukesh-RM/D2Dock.git
   ```
2. Build and install using the `Makefile`:
   ```bash
   cd D2Dock
   make
   ```

#### From the release zip (works on any distro)

Download the zip from [Releases](https://github.com/Mukesh-RM/D2Dock/releases) and install it:

```bash
gnome-extensions install --force dash2dock-lite-v51.0.zip
# then log out and back in on Wayland
gnome-extensions enable dash2dock-lite@icedman.github.com
```

#### Upstream GNOME Extensions listing (GNOME 42–50 only)

This fork is not published on extensions.gnome.org. The upstream listing is [Dash2Dock Animated](https://extensions.gnome.org/extension/4994/dash2dock-lite/).

## Theme Support

Export your settings under **Style** > **Themes Button** > **"Export"**...

This will be saved to `/tmp/theme.json`. Edit this JSON file and save it under `~/.config/d2da/themes` or at `{extension_path}/themes` so that it becomes available in the extension settings app.

## Custom Icons

Create a folder under `~/.config/d2da/icons` and place your SVG icons there. Then create a file under `~/.config/d2da/icons.json` using the following format:

```json
{
  "icons": {
     "view-app-grid-symbolic": "icons/show-apps-icon.svg",
     "user-trash": "icons/my-own-trash.svg",
     "user-trash-full": "icons/my-own-trash-full.svg"
  }
}
```

You may also use **icon names** from your favorite icon theme using the following format:

```json
{
  "icons": {
     "view-app-grid-symbolic": "show-apps-icon",
     "user-trash": "trash",
     "user-trash-full": "trash-full"
  }
}
```

The icons `show-apps-icon`, `trash`, and `trash-full` must be available in your icon theme folder.

Alternatively, you may override icons via app ID:

```json
{
   "apps": {
      "spotify_spotify": "icons/spotify.svg"
   }
}
```

Check the logs to see the icon names currently being used by Dash2Dock Animated. Search for log text such as:

```sh
Icon created "user-trash"
```

## Custom Config

Create a file `config.json` under the folder `~/.config/d2da/`

```json
{
  "file-explorer": "nemo",
  "icon-size": "24"
}
```

* Disable then enable the extension to load the configuration
* `file-explorer` overrides the default "nautilus"
* `icon-size` overrides the icon scale from the preferences panel

## Custom CSS

Create a file `style.css` under the folder `~/.config/d2da/`

For now, you will have to use Looking Glass (GNOME's built-in debugger) to inspect class names and styles.

## Blurred Background

The blurred background feature requires **ImageMagick** to be installed on the system. This generates the blurred image based on the desktop wallpaper.

## GNOME 42, 43, 44 Support

To build and install Dash2Dock Animated for older versions (prior to GNOME 45), run:

```bash
make g44
```

## Bug Reporting

When reporting bugs, please include the following details:

* Linux Flavor/Distribution and version
* GNOME version (e.g. 45.xx)
* Dash2Dock Animated release number

Check for any exceptions in the logs by running the following in the terminal:

```bash
journalctl /usr/bin/gnome-shell -f -o cat
```

To check for incompatibilities with other extensions, try running Dash2Dock Animated with all other extensions disabled.

To check for lag or inefficiency, run the following in the terminal and observe `gnome-shell` CPU usage:

```bash
top -d 0.5
```

On a Dell XPS 13 (i5-6200U), CPU usage is about 50% with icon quality set to High, frame rate set to High, and shadows enabled.

Please be specific about the errors encountered, and attach screenshots if possible.

## Testing Rig

* Fedora 43 (GNOME 49)
* Arch Linux (GNOME 49)
* Fedora 37 Live (GNOME 42)
* Ubuntu 23 (GNOME 45)

## License

Distributed under the GPL 3.0 License. See [LICENSE](LICENSE) for more information.
