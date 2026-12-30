cask "whatsblood" do
  version "0.4.0"
  sha256 "ed8cc992f324adf05a1c43c248bb21b1a4aec20304ea14d589643075345ee169"

  url "https://github.com/jravolio/whatsblood/releases/download/v#{version}/WhatsBlood-macOS-arm64.zip"
  name "WhatsBlood"
  desc "Offline inbox with a command-line client for agents"
  homepage "https://github.com/jravolio/whatsblood"

  depends_on arch: :arm64
  depends_on macos: :sequoia

  app "WhatsBlood for Mac/WhatsBlood.app"
  # The launcher finds its app beside itself. A plain binary symlink changes $0.
  command_wrapper "wblood", executable: "#{staged_path}/WhatsBlood for Mac/wblood"
  command_wrapper "wblood-headless",
                  executable: "#{appdir}/WhatsBlood.app/Contents/MacOS/WhatsBlood",
                  args:       ["--headless"]

  caveats <<~EOS
    Offline preview with fictional messages. The app is signed ad hoc and
    has no Apple notarization. Gatekeeper may block it on first launch.
    Run wblood --once status to check the CLI without opening a window.
    Guides, example add-ons and themes are in
      #{staged_path}/WhatsBlood for Mac
    Upgrading from 0.3.0 starts a fresh sample. Your earlier data stays on
    disk and is not imported.
  EOS
end
