#!/usr/bin/env python3
"""Verify an optimized Plugin Skins directory against the original three-theme build."""

import argparse
import hashlib
import json
from pathlib import Path

from PIL import Image, ImageChops


THEMES = ("microq", "alt", "phoenix")
ASSET_FIELDS = ("image", "filmStrip", "onImage", "offImage")


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def widget_data(component, kind):
    return [entry for entry in component["componentsData"] if entry["componentData"]["type"] == kind]


def definitions(page_data):
    return {entry["key"]: entry["value"] for entry in page_data["componentDefinitions"]["localComponentDefinitions"]}


def bounds(entry):
    return tuple(map(int, entry["bounds"]["bounds"].split()))


def paint_background(folder, component):
    rendered = Image.new("RGB", (1280, 628))
    for layer in widget_data(component, "Image"):
        x, y, w, h = bounds(layer)
        with Image.open(folder / layer["componentData"]["data"]["image"]) as part:
            assert part.size == (w, h)
            rendered.paste(part, (x, y))
    return rendered


def verify_menu(reference, optimized, folder, options):
    assert widget_data(reference, "Button"), "Missing buttons in reference menu"
    old, new = (widget_data(component, "Button") for component in (reference, optimized))
    assert len(old) == len(new) == len(options) + 1
    children = optimized["componentsData"]
    for before, after in zip(old, new):
        source, target = (item["componentData"]["data"] for item in (before, after))
        assert bounds(before) == bounds(after)
        assert before["handle remapping"] == after["handle remapping"]
        assert {k: v for k, v in source.items() if k not in ASSET_FIELDS} == {
            k: v for k, v in target.items() if k not in ASSET_FIELDS
        }
        if after["componentData"]["name"] == "close":
            continue
        position = children.index(after)
        fill, label = children[position - 2:position]
        assert fill["componentData"]["type"] == "Image"
        assert label["componentData"]["type"] == "Label"
        assert label["componentData"]["data"]["type"] == "Text"
        assert label["componentData"]["data"]["handleName"] == "Data"
        assert label["componentData"]["data"]["text"] == options[target["buttonId"]]
        assert label["bounds"]["acceptsHWFocus"] == "No"
        x, y, w, h = bounds(after)
        tx, ty, tw, th = bounds(label)
        fx, fy, fw, fh = bounds(fill)
        assert x < fx <= tx < tx + tw <= fx + fw < x + w
        assert y < fy <= ty < ty + th <= fy + fh < y + h
        for field in ("onImage", "offImage"):
            with Image.open(folder / target[field]) as state:
                assert state.size == (w, h)
                assert state.getchannel("A").crop((tx - x, ty - y, tx - x + tw, ty - y + th)).getextrema() == (1, 1)


def assets(folder):
    files = {}
    for file in folder.glob("*.png"):
        with Image.open(file) as im:
            digest = hashlib.sha256(im.tobytes()).digest()
            files[file.name] = (im.size, im.mode, digest)
    return files


def verify_assets(folder, files, definitions, tabs, knob_frames, dial_frames):
    assert len(set(files.values())) == len(files), "Duplicate decoded images"
    refs = set()
    components = list(definitions.values()) + [tab["componentDefinition"] for tab in tabs]
    for component in components:
        for entry in component["componentsData"]:
            data = entry["componentData"]["data"]
            refs.update(data[field] for field in ASSET_FIELDS if data.get(field))
            if data.get("knobType") == "FilmStrip":
                frames = dial_frames if "dial_vv" in data["filmStrip"] else knob_frames
                _, _, w, h = bounds(entry)
                assert data["numFrames"] == frames
                assert files[data["filmStrip"]][0] == (w, h * frames)
    assert refs == files.keys(), f"Missing or unused assets in {folder}: {refs ^ files.keys()}"


def mib(files):
    return sum(w * h * 4 for (w, h), _, _ in files.values()) / 1024**2


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reference", type=Path)
    parser.add_argument("optimized", type=Path)
    parser.add_argument("--theme", choices=THEMES)
    parser.add_argument("--knob-frames", type=int, default=49)
    parser.add_argument("--dial-frames", type=int, default=32)
    args = parser.parse_args()
    before, after = [read_json(p / "TUI.json")["pageData"] for p in (args.reference, args.optimized)]
    old_defs, new_defs = definitions(before), definitions(after)
    assert read_json(args.reference / "Q-Links.json") == read_json(args.optimized / "Q-Links.json")
    assert before["replacementStrings"] == after["replacementStrings"]
    assert len(before["tabs"]) == len(after["tabs"])
    themes = (args.theme,) if args.theme else THEMES
    checked_art = set()
    for old_tab, new_tab in zip(before["tabs"], after["tabs"]):
        assert {k: v for k, v in old_tab.items() if k != "componentDefinition"} == {
            k: v for k, v in new_tab.items() if k != "componentDefinition"
        }
        old_bg = [entry for entry in old_tab["componentDefinition"]["componentsData"] if entry["componentData"]["name"] == "bg"]
        new_bg = [entry for entry in new_tab["componentDefinition"]["componentsData"] if entry["componentData"]["name"] == "bg"]
        assert len(new_bg) == len(themes)
        for theme, new in zip(themes, new_bg):
            old = old_bg[THEMES.index(theme)]
            asset = old["componentData"]["data"]["image"]
            art_name = new["componentData"]["type"]
            assert bounds(old) == bounds(new)
            assert new_defs[art_name]["ignoreMousePresses"]
            if art_name not in checked_art:
                with Image.open(args.reference / asset) as original:
                    rendered = paint_background(args.optimized, new_defs[art_name])
                    assert ImageChops.difference(original.convert("RGB"), rendered).getbbox() is None, art_name
                checked_art.add(art_name)
    option_lists = {}
    for replacement in before["replacementStrings"]:
        options = replacement["value"]
        digest = hashlib.md5("|".join(options).encode()).hexdigest()[:8]
        option_lists[f"list_{len(options)}_{digest}"] = options
    for key, definition in new_defs.items():
        if key.startswith(("list_", "alt_list_", "phoenix_list_")):
            reference_key = f"{args.theme}_{key}" if args.theme in ("alt", "phoenix") else key
            list_key = key.removeprefix("alt_").removeprefix("phoenix_")
            verify_menu(old_defs[reference_key], definition, args.optimized, option_lists[list_key])
    skin_button_count = sum(
        entry["componentData"]["name"] == "skin_next"
        for tab in after["tabs"]
        for entry in tab["componentDefinition"]["componentsData"]
    )
    assert bool(skin_button_count) == (len(themes) > 1)
    old_files, new_files = assets(args.reference), assets(args.optimized)
    verify_assets(args.optimized, new_files, new_defs, after["tabs"], args.knob_frames, args.dial_frames)
    print(f"{len(checked_art)} backgrounds pixel-identical. Menus, tabs and Q-Links match the reference.")
    print(f"PNG: {len(old_files)} -> {len(new_files)}. Decoded at 4 bytes/pixel: {mib(old_files):.2f} -> {mib(new_files):.2f} MiB.")


if __name__ == "__main__":
    main()
