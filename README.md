# WhatsBlood for Homebrew

Install [WhatsBlood](https://github.com/jravolio/whatsblood) with one command. Both packages use the same offline sample of 100,000 fictional messages. There is no WhatsApp login, sync or network delivery.

## Apple silicon · macOS 15 or later

```sh
brew install --cask jravolio/tap/whatsblood
```

Open **WhatsBlood** from Applications. The cask also installs `wblood` and `wblood-headless`. The app is signed ad hoc and has no Apple notarization, so Gatekeeper may block it. [Build from source](https://github.com/jravolio/whatsblood#run-on-mac) if you prefer.

## Linux x86_64 · CLI only

```sh
brew install jravolio/tap/wblood
```

The Linux kit needs glibc, `/proc` and `/usr/bin/python3` with SQLite. Tested on Ubuntu 24.04.

## Try it

From any directory, even with the window closed, run

```sh
wblood --once status
wblood --once search "bottom bell" --limit 3
```

The search finds a voice note by its supplied transcript. To keep a session running for several agents, start `wblood-headless` with the app closed. After it prints `ready`, run `wblood` commands without `--once` in another terminal. Press Control-C to stop the session.

## Writing profiles, add-ons and themes

Run these examples in an empty folder so the exports won't overwrite your edits. `VOICE.md` covers patterns across chats. `VOICE-chat-1.md` covers just chat 1.

```sh
wblood --once voice --global --markdown > VOICE.md
wblood --once voice --chat 1 --markdown > VOICE-chat-1.md
```

Start an add-on in your own folder. Add-ons run with your full account access, so read the code first.

```sh
wblood plugin new ~/my-add-on
wblood --once plugin run ~/my-add-on latest --allow messages --chat 1 --text
```

On a Mac, add-ons use the `python3` from Apple's Command Line Tools. For themes, open **Settings › Appearance › Custom look** in the app.

The CLI comes with guides, two example add-ons and five themes. Open their folder with the command for your system.

**Mac**

```sh
cd "$(brew --caskroom)"/whatsblood/*/"WhatsBlood for Mac"
```

**Linux**

```sh
cd "$(brew --prefix)/share/doc/wblood"
```

Homebrew replaces that folder on every update. Copy an example out before you edit it or run `wblood plugin add`.

```sh
cp -R examples/plugins/catch-up ~/my-catch-up
chmod -R u+w ~/my-catch-up
```

## Update or remove

**Coming from 0.3.0?** Version 0.4.0 starts with a fresh sample in a new data folder. Your earlier messages, drafts and suggestions stay on disk, but this version does not import them. Scripts that set a data folder or socket need `WBLOOD_DATA_HOME` and `WBLOOD_SOCKET`. Use a new checkpoint file for `wblood watch`.

Before updating or removing, copy out any edits or drafts you need, quit WhatsBlood and stop any headless session.

| Platform | Update | Remove |
| --- | --- | --- |
| Mac | `brew upgrade --cask whatsblood` | `brew uninstall --cask whatsblood` |
| Linux | `brew upgrade wblood` | `brew uninstall wblood` |

Uninstalling leaves your local sample and drafts in place.

[Agent guide](https://github.com/jravolio/whatsblood/blob/main/docs/AGENT.md) · [Writing profiles](https://github.com/jravolio/whatsblood/blob/main/docs/VOICE.md) · [Add-ons](https://github.com/jravolio/whatsblood/blob/main/docs/PLUGINS.md) · [Themes](https://github.com/jravolio/whatsblood/blob/main/docs/CUSTOMIZATION.md) · [Release downloads](https://github.com/jravolio/whatsblood/releases/latest) · [MIT license](LICENSE)
