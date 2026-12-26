# agentop themes

Download a JSON file from the collection and import it into [agentop](https://github.com/lulurun/agentop). Each file includes light and dark modes.

| Theme | Preview | Download | Compatibility |
| --- | --- | --- | --- |
| [Aurora Inspired](themes/aurora/) | [Light](themes/aurora/screenshots/desktop-light-workspace.png) · [Dark](themes/aurora/screenshots/desktop-dark-workspace.png) | [JSON](https://raw.githubusercontent.com/lulurun/agentop-themes/main/themes/aurora/aurora-inspired.json) | Schema 1 · Any viewer with theme import |
| [Aurora Inspired Effects](themes/aurora/EFFECTS.md) | [Light](themes/aurora/screenshots/effects-desktop-light-workspace.png) · [Dark](themes/aurora/screenshots/effects-desktop-dark-workspace.png) | [JSON](https://raw.githubusercontent.com/lulurun/agentop-themes/main/themes/aurora/aurora-inspired-effects.json) | Schema 2 · Requires [7004029](https://github.com/lulurun/agentop/commit/7004029) or later |
| [Foundry](themes/foundry/) | — | [JSON](https://raw.githubusercontent.com/lulurun/agentop-themes/main/themes/foundry/foundry.json) | Schema 1 · Requires [2ff606b](https://github.com/lulurun/agentop/commit/2ff606b) or later |
| [Foundry Glass Docked](themes/foundry/) | — | [JSON](https://raw.githubusercontent.com/lulurun/agentop-themes/main/themes/foundry/foundry-glass-docked.json) | Schema 4 · Requires agentop [v5.1.0](https://github.com/lulurun/agentop/releases/tag/v5.1.0) or later |
| [Foundry Glass](themes/foundry/) | — | [JSON](https://raw.githubusercontent.com/lulurun/agentop-themes/main/themes/foundry/foundry-glass.json) | Schema 5 · Requires agentop [v5.1.0](https://github.com/lulurun/agentop/releases/tag/v5.1.0) or later |

## Install a theme

1. Save the linked JSON file. If it opens as text, use **Save As**.
2. In agentop, open **Settings → Import theme…**, select the file and press **Confirm** within 15 seconds.
3. Switch between installed themes under **Theme**. Choose light, dark or device settings under **Appearance**.

You can install both Aurora editions, and all three Foundry editions, side by side. Themes are saved in the current browser for the current viewer address. To update one, import the newer file with the same ID and choose **Apply and review**, then **Confirm**.

[![Aurora Inspired Effects in dark mode](themes/aurora/screenshots/effects-desktop-dark-settings-glow.png)](themes/aurora/)

## Add a theme

1. Create a folder under [themes/](themes/) for the theme family. Keep its README, previews, source files and any build tools together. See [Aurora](themes/aurora/) for an example.
2. Follow the [agentop theme format](https://github.com/lulurun/agentop/blob/main/docs/0_10_01_ui-themes.md). Give each installable edition a unique, stable ID and save it as `<id>.json` in the family folder.
3. Test the import in both modes. Document compatibility, credits and any build steps, then add a row above with preview links and a raw JSON download.
4. Run `python3 tools/check_themes.py` from the repository root to check the catalog and file layout.

The two Aurora JSON files at the repository root keep earlier download links working. When updating Aurora, copy its updated JSON files there too.

[MIT license](LICENSE)
