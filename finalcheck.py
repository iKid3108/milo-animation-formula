import main

lines= main.TEXT.splitlines()
checks= {
    "light":lines[4] == "LIGHT: slate-bluerain toamber lantern key, risingscene to scene; CAMERA: oneslow dolly move pershot,no cuts.",
    "scene3": lines[7].startswith("3 guttercrossing, low trackingshot through reflections303:"),
    "scene5":lines[9] == "5 facein lantern glow, rack-focus 2700K: <MILO>.",
    "func":main.write_entry_file.__name__ == "write_entry_file",
    "chars": 900 <= len(main.TEXT) <=1000,
}
for k, v in checks.items():
print(k, v)
print("all", all(checks.values()))
