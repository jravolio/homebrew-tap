class Wblood < Formula
  desc "Search and draft replies in the offline WhatsBlood sample inbox"
  homepage "https://github.com/jravolio/whatsblood"
  url "https://github.com/jravolio/whatsblood/releases/download/v0.3.0/WhatsBlood-CLI-linux-x86_64.tar.gz"
  sha256 "686583c33decf601bdc8cacd3e1c412c74bd73893159c659dde29355db86bcbb"
  license "MIT"

  depends_on arch: :x86_64
  depends_on :linux

  def install
    libexec.install "build", "scripts", "wblood", "Notices"
    doc.install "docs/AGENT.md", "cli/README.md" => "CLI.md"
    bin.write_exec_script libexec/"wblood"
    (bin/"wblood-headless").write_env_script libexec/"scripts/headless", {}
  end

  def caveats
    <<~EOS
      The sample uses /usr/bin/python3 with SQLite support.
      Try wblood --once status or start a session with wblood-headless.
    EOS
  end

  test do
    Dir.mktmpdir("wblood-", "/tmp") do |dir|
      ENV["FIO_DATA_HOME"] = "#{dir}/data"
      ENV["FIO_SOCKET"] = "#{dir}/run/ipc"
      status = JSON.parse(shell_output("#{bin}/wblood --once status"))
      assert status.fetch("synthetic")
      assert_equal 100_000, status.fetch("messages")
      hits = JSON.parse(shell_output("#{bin}/wblood --once search 'bottom bell' --limit 3"))
      assert_equal 2, hits.fetch("messages").length
    end
  end
end
