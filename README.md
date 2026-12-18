<p align="center">
  <img src="https://diosgen.adx.cool/assets/brand/app-icon.svg" width="96" alt="">
</p>

<h1 align="center">dIOSgen</h1>

<p align="center">
  A Mac app that organises your iPhone Home Screen, over Wi-Fi, with the AI of your choice.<br>
  Free.
</p>

<p align="center">
  <a href="https://diosgen.adx.cool">Website</a> ·
  <a href="https://diosgen.adx.cool/fr/">Site en français</a> ·
  <a href="../../releases">Releases</a> ·
  <a href="../../issues">Issues</a>
</p>

![The dIOSgen window sorting a synthetic Home Screen by icon colour](https://diosgen.adx.cool/assets/brand/og.png)

<sub>Illustration with invented apps. The app shows your own iPhone.</sub>

---

dIOSgen reads your iPhone's Home Screen and shows every page side by side on your Mac. Type what you want ("put the games in a folder", "travel apps on page 1"), or pick a template: by icon colour, alphabetical, by theme in folders, by usage. dIOSgen proposes a layout, you keep or refuse each group, and you click **Apply**. The new layout goes to the iPhone over Wi-Fi, after a full backup.

> **Status: not released yet.** This repository holds the project page, the releases and the issue tracker. Watch it (**Watch › Custom › Releases**) to hear when the first version is out. The interface is in French for now; English is planned.
>
> **Download:** once the first version is out, the notarized DMG will be at [releases/latest/download/dIOSgen.dmg](../../releases/latest/download/dIOSgen.dmg) (macOS 26, Apple Silicon, free).

## Contents

- [What it does](#what-it-does)
- [Requirements](#requirements)
- [Getting started](#getting-started)
- [Choosing an AI](#choosing-an-ai)
- [Sorting by usage (Screen Time)](#sorting-by-usage-screen-time)
- [AI agents (MCP)](#ai-agents-mcp)
- [Templates and themes](#templates-and-themes)
- [Wallpapers and widget pages](#wallpapers-and-widget-pages)
- [Safety](#safety)
- [What dIOSgen can't do](#what-diosgen-cant-do)
- [Pricing](#pricing)
- [Feedback](#feedback)
- [Credits](#credits)

## What it does

- **Every page at once.** Your whole Home Screen side by side, with a tray for apps you set aside and the App Library. Drag, drop, undo. The window uses your wallpaper.
- **Sort with a sentence.** Type a request in the bar and the AI groups your apps into pages, folders or the App Library.
- **Seven built-in templates.** By usage, Alphabetical, By icon colour, By theme in folders, Essentials on page 1, Travel, Focus. Colour and alphabet are computed on the Mac, instantly, without AI. You can edit them, reset them and write your own.
- **Review before anything moves.** Each proposed group is shown in place. Keep it, refuse it, or send it to a folder or the App Library.
- **Folders.** Create, fill, rename, reorder inside. An open folder shows wide in the window, its pages side by side, with **By name**, **By usage** and **Take apart**; drag an app out onto any page. The **…** menu can merge duplicate folders. After an AI sort, no folder has more than 14 apps and no two folders share a name.
- **Named layouts.** Save "Home", switch to "Travel", come back to "Home". New apps go at the end; removed apps are listed.
- **Wi-Fi.** One cable to pair, then everything goes over Wi-Fi on the same network.
- **Backups.** A full backup before every write, a readback after, and a Backups menu to restore any of them.

## Requirements

| | |
|---|---|
| Mac | Apple Silicon, macOS 26 or later |
| iPhone | iOS 17 or later (iPad is not supported) |
| Optional | Apple Intelligence turned on, for the free on-device model |

## Getting started

1. **Pair once by cable.** Plug in the iPhone, unlock it and tap **Trust**. Choose **USB** in the toolbar.
2. **Then use Wi-Fi.** Choose **Wi-Fi** in the toolbar. The Mac and the iPhone must be on the same network. macOS asks for local network access the first time; allow it.
3. **No iPhone at hand?** Choose **Demo**. It loads a synthetic Home Screen so you can try templates, layouts and the interface.

## Choosing an AI

Pick the source in the bar at the bottom of the window. The settings list what's available on this Mac.

| Source | Cost | Where it runs |
|---|---|---|
| Apple's on-device model | Free | On your Mac (needs Apple Intelligence). Understands requests in English, French, German, Spanish and Italian |
| Ollama | Free | On your Mac |
| LM Studio, or any service on `localhost` | Free | On your Mac |
| `claude` or `codex` command-line tools | Your existing plan | The provider's servers |
| Any OpenAI-compatible or Anthropic API (OpenAI, Mistral, Gemini, OpenRouter, Groq…) | Your key | The provider's servers |

Keys are stored in the macOS Keychain.

**What the AI receives:** app names, where they are, and your sentence. Screen Time minutes are sent to an online AI only if you tick the box. Local and on-device sources send nothing off your Mac.

## Sorting by usage (Screen Time)

The **By usage** template puts what you open every day on your pages and puts rarely used apps in a folder and never-opened ones in « To delete ». It reads the Screen Time data your iPhone shares with your Mac:

1. On the iPhone and on the Mac, turn on **Share Across Devices** in Screen Time settings, with the same Apple Account.
2. Give dIOSgen **Full Disk Access** (System Settings › Privacy & Security).

**Clean up** gathers the apps you never open, or open less than a minute a day, in a « To delete » folder on page 1. **By usage** fills the same folder, so you only ever get one. An app installed recently can show up there: check it first. Apple apps that iOS won't let you delete are never suggested; they stay with the rarely used ones.

**Deleting apps.** dIOSgen can delete any app from the Mac: hover it on your pages and click its cross, or right-click it. In « To delete » the cross is always shown and **Choose apps…** ticks several. Guards: USB only, with a single iPhone plugged in, the one that was read; you tick the full-backup box and type « DELETE » every time; apps iOS protects never get a cross; you get a result app by app, then the iPhone is read again, and the layout you're preparing and an open proposal stay as they are. It can't be undone: the app and its data on the iPhone are gone. The app can be downloaded again from the App Store, but not its data outside iCloud. You can still delete apps on the iPhone yourself.

## AI agents (MCP)

dIOSgen includes an MCP server, so an agent such as Claude Code, Codex or Cursor can read your Home Screen and propose a layout. It's off by default.

1. In dIOSgen, open **Réglages › Agents** and allow agents.
2. Copy the line shown there. For Claude Code it looks like this:

   ```sh
   claude mcp add diosgen -- "/Applications/dIOSgen.app/Contents/MacOS/diosgen-mcp"
   ```

   For Codex, add to `~/.codex/config.toml`:

   ```toml
   [mcp_servers.diosgen]
   command = "/Applications/dIOSgen.app/Contents/MacOS/diosgen-mcp"
   ```

   Any other stdio MCP client can run the same binary.

| Tool | What it does |
|---|---|
| `read_home_screen` | Returns apps, pages, folders and the Dock |
| `propose_layout` | Sends groups (a page, a folder or the App Library) to dIOSgen for you to review |

The agent can't accept its own proposal and can't write to the iPhone. The app listens on `127.0.0.1` only, and every request needs a token. What the agent reads goes to its AI provider.

## Templates and themes

A template is an instruction, never a list of your apps. You can share one as a `.diosrecipe` file or a `diosgen://recipe` link; dIOSgen shows the full instruction before you add it, and a template never runs on its own.

The app includes a community gallery: eight templates (Digital detox, Student, Minimalist, Parent, Creative, Remote work, One-handed, Weekend) under **Templates › Communauté**, and five themes under **Personnaliser › Thème**.

**Suggest a template:** in dIOSgen, open it, then **Partager › Enregistrer le fichier…**, and attach the `.diosrecipe` file to a [new issue](../../issues/new). Keep the instruction under 2,000 characters, in English or French, with no personal data and no links.

## Wallpapers and widget pages

Open **Personnaliser**:

Customise is in beta. It reopens where you left it.

- **Wallpapers**: drawn from your colours (plain, gradient, halos, stripes), your own photo, or an AI image made with Apple Intelligence (Image Playground) or your own model (Draw Things on your Mac, or your OpenAI, Gemini or OpenRouter key). Sent by AirDrop at your iPhone's size; you set it yourself, iOS doesn't let a Mac change the wallpaper.
- **Widget pages** (Zen, Dashboard, Essentials & calendar, Calm), *coming soon*: page 1 will keep your widgets and a few apps, the rest going to the App Library. They show in the app but don't run yet; moving widgets is coming soon too. dIOSgen can't create or remove widgets.
- **Themes** (`.diostheme`): a wallpaper, an icon style and a widget page in one file.
- **Custom icons**: tinted, initials, redrawn by AI in one style, or your own picture on any app. iOS doesn't let anyone change an app's icon, so dIOSgen prepares one picture and one shortcut per app that opens it, and sends them by AirDrop. You place each icon yourself on the iPhone, in about 30 seconds per app. Any app works. A Shortcuts banner shows for a second when the app opens, and these icons show no notification badges. **New** makes icons only for apps added since, in the same design.

## Safety

- **Only Apply writes to the iPhone.** The AI, a template, an agent or a script can only propose.
- **Backup, write, readback.** The whole layout is saved before each write and read back after it.
- **Restore** any backup from the Backups menu.
- **Nothing deleted behind your back.** dIOSgen moves and groups icons. It deletes an app only when you click its cross, over USB, after you confirm a backup and type the word.
- **Widgets, the Dock and existing folders** stay where they are unless a template or your request includes them.

## What dIOSgen can't do

- Run on the iPhone. iOS doesn't allow an app to rearrange the Home Screen, so the work happens on the Mac.
- Set the wallpaper, or create or delete widgets.
- Work with iPad.
- Write anything without the Mac and the iPhone on the same network (or a cable).

## Pricing

dIOSgen is free, all of it: sorting, templates, wallpapers and icons, and widget pages when they arrive. No account, no subscription. The only possible cost is an online AI you choose to use with your own key (OpenAI, Claude, Gemini…), billed by that provider. Apple's model and Ollama cost nothing.

## Feedback

Bugs, questions and ideas go in [Issues](../../issues). Please say which Mac, macOS version, iPhone and iOS version you use, and whether you were on USB or Wi-Fi.

## Credits

dIOSgen builds on:

- [Rejig](https://github.com/rejig-app/rejig) (MIT)
- [ios-homescreen](https://github.com/YakupEmreYerli/ios-homescreen) by Yakup Emre Yerli (MIT)
- [pymobiledevice3](https://github.com/doronz88/pymobiledevice3) (GPL-3.0-or-later)

dIOSgen is not affiliated with Apple. iPhone, iOS, macOS and Apple Intelligence are trademarks of Apple Inc. Other product names belong to their owners.
