# Charm vhs script for yc-paxel demo
Output assets/demo.gif
Output assets/demo.mp4

Set FontSize 14
Set Width 1200
Set Height 600
Set Theme "Catppuccin Mocha"

Type "py scripts/paxel_runner.py --preflight"
Sleep 500ms
Enter
Sleep 3s

Type "py scripts/paxel_runner.py --mode workspace --dry-run"
Sleep 500ms
Enter
Sleep 2s
