class Wblood < Formula
  desc "Search and draft replies in the offline WhatsBlood sample inbox"
  homepage "https://github.com/jravolio/whatsblood"
  url "https://github.com/jravolio/whatsblood/releases/download/v0.4.0/WhatsBlood-CLI-linux-x86_64.tar.gz"
  sha256 "aeff5ef4011ab01d9c8ef57cd508bdfd57f29d5c1a78568a4d643993f6c35174"
  license "MIT"

  depends_on arch: :x86_64
  depends_on :linux

  def install
    # The launcher needs sdk beside it, and the guides link to files across the kit.
    libexec.install "build", "scripts", "wblood", "Notices", "sdk", "examples", "docs", "cli"
    doc.install_symlink libexec/"docs", libexec/"examples", libexec/"cli"
    bin.write_exec_script libexec/"wblood"
    (bin/"wblood-headless").write_env_script libexec/"scripts/headless", {}
  end

  def caveats
    <<~EOS
      The sample uses /usr/bin/python3 with SQLite support.
      Try wblood --once status or start a session with wblood-headless.
      Guides and example add-ons are in #{HOMEBREW_PREFIX}/share/doc/wblood.
      Upgrading from 0.3.0 starts a fresh sample. Your earlier data stays on
      disk and is not imported.
    EOS
  end

  test do
    Dir.mktmpdir("wblood-", "/tmp") do |dir|
      ENV["WBLOOD_DATA_HOME"] = "#{dir}/data"
      ENV["WBLOOD_SOCKET"] = "#{dir}/run/ipc"
      status = JSON.parse(shell_output("#{bin}/wblood --once status"))
      assert status.fetch("synthetic")
      assert_equal 100_000, status.fetch("messages")
      hits = JSON.parse(shell_output("#{bin}/wblood --once search 'bottom bell' --limit 3"))
      assert_equal 2, hits.fetch("messages").length
      assert_path_exists doc/"docs/VOICE.md"
      addon = doc/"examples/plugins/catch-up"
      brief = JSON.parse(shell_output("#{bin}/wblood --once plugin run #{addon} brief --allow messages --chat 2"))
      assert_equal "catch-up", brief.fetch("plugin")
    end
  end
end
