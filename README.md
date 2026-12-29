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

## Update or remove

| Platform | Update | Remove |
| --- | --- | --- |
| Mac | `brew upgrade --cask whatsblood` | `brew uninstall --cask whatsblood` |
| Linux | `brew upgrade wblood` | `brew uninstall wblood` |

Quit WhatsBlood and stop any headless session first. Uninstalling leaves your local sample and drafts in place.

[Agent guide](https://github.com/jravolio/whatsblood/blob/main/docs/AGENT.md) · [Release downloads](https://github.com/jravolio/whatsblood/releases/latest) · [MIT license](LICENSE)
