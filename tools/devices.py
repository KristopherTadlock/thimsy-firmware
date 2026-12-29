#!/usr/bin/env python3
"""Writes DEVICES.md from devices.json, and checks both.

  python tools/devices.py build   write DEVICES.md
  python tools/devices.py check   check devices.json and that DEVICES.md matches it

Needs only Python 3.10 or newer. Opens no network connection.
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "devices.json"
TABLE = ROOT / "DEVICES.md"

ALLOWED = {
    "system": {"android", "linux", "both", "other"},
    "os": {"android", "linux", "other"},
    "date_kind": {"release", "file", "announced", None},
    "package": {"full", "update", "online-only", "unknown"},
    "publisher": {"maker", "third-party"},
    "link": {"alive", "dead", "refused", "not-opened"},
    "basis": {"seen", "inferred"},
    "support": {"released", "testing", "community"},
}
DEVICE_KEYS = {"id", "name", "maker", "chip", "system", "firmware", "custom_firmware",
               "lineageos_official", "lineageos_codename", "linux_firmware_source", "note"}
FIRMWARE_KEYS = {"os", "version", "date", "date_kind", "package", "from_version", "size", "url",
                 "page", "publisher", "link", "basis", "note"}
CUSTOM_KEYS = {"name", "url", "support", "basis"}
SYSTEMS = {"android": "Android", "linux": "Linux", "both": "Android, Linux", "other": "Other"}
LINKS = {"alive": "opens", "dead": "**dead**", "refused": "refused our check", "not-opened": "not checked"}


def problems(data):
    """Everything wrong with devices.json, as readable lines."""
    found = []
    ids = set()

    def check(where, item, keys):
        if set(item) != keys:
            found.append(f"{where}: fields differ: {sorted(set(item) ^ keys)}")
        for key, allowed in ALLOWED.items():
            if key in keys and item.get(key) not in allowed:
                found.append(f"{where}: {key} is {item.get(key)!r}")
        for key in ("url", "page"):
            if key in keys and item.get(key) and not item[key].startswith(("https://", "http://")):
                found.append(f"{where}: {key} is not a web address: {item[key]!r}")

    for device in data["devices"]:
        name = device.get("id", "?")
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)+", name):
            found.append(f"{name}: id must look like maker-model")
        if name in ids:
            found.append(f"{name}: listed twice")
        ids.add(name)
        check(name, device, DEVICE_KEYS)
        for number, item in enumerate(device.get("firmware", []), 1):
            where = f"{name}, firmware {number}"
            check(where, item, FIRMWARE_KEYS)
            if item.get("date") and not re.fullmatch(r"\d{4}(-\d\d(-\d\d)?)?", item["date"]):
                found.append(f"{where}: date is {item['date']!r}")
            if item.get("link") in ("alive", "dead", "refused") and not item.get("url"):
                found.append(f"{where}: says the link was tried, but has no link")
        for item in device.get("custom_firmware", []):
            check(f"{name}, {item.get('name')}", item, CUSTOM_KEYS)
        if not device.get("firmware") and not device.get("note"):
            found.append(f"{name}: nothing found, but no note says so")
    for row in data.get("not_researched", []):
        if set(row) != {"id", "name", "chip", "kind", "custom_firmware"} or row["id"] in ids:
            found.append(f"not_researched {row.get('id')}: wrong fields or listed twice")
        ids.add(row.get("id"))
    if data["devices"] != sorted(data["devices"], key=order):
        found.append("devices are not sorted by maker and name")
    return found


def order(device):
    return [int(part) if part.isdigit() else part
            for part in re.split(r"(\d+)", f"{device['maker']} {device['name']}".lower())]


def cell(text):
    return str(text).replace("|", "\\|").replace("\n", " ")


def firmware_line(item, with_link=True):
    guess = " (inferred)" if item["basis"] == "inferred" else ""
    version = item["version"] or "version not stated"
    text = f"[{cell(version)}]({item['url']})" if with_link and item["url"] else cell(version)
    kind = {"full": "full package", "online-only": "only over the air or announced, no file found",
            "unknown": "type not stated",
            "update": "update" + (f" from {item['from_version']}" if item["from_version"] else " only")}
    parts = [kind[item["package"]]]
    if item["size"]:
        parts.append(item["size"])
    if item["date"]:
        parts.append(item["date"] + {"file": " (file date)", "announced": " (announced)"}.get(item["date_kind"], ""))
    parts.append("from the maker" if item["publisher"] == "maker" else "third party")
    if item["url"]:
        parts.append("link " + LINKS[item["link"]])
    return f"{text}{guess}: {cell(', '.join(parts))}"


def newest(device):
    """The newest entry per system: the first one, as entries are listed newest first."""
    seen, out = set(), []
    for item in device["firmware"]:
        if item["os"] not in seen:
            seen.add(item["os"])
            out.append(item)
    return out


def best_full(device):
    return [item for item in device["firmware"] if item["package"] == "full" and item["link"] == "alive"]


def custom(device):
    marks = {"released": "", "testing": " (testing)", "community": " (community)"}
    items = [f"[{cell(c['name'])}]({c['url']}){marks[c['support']]}{' (inferred)' if c['basis'] == 'inferred' else ''}"
             if c["url"] else f"{cell(c['name'])}{marks[c['support']]}" for c in device["custom_firmware"]]
    return ", ".join(items) or "none found"


def render(data):
    devices = data["devices"]
    with_file = [d for d in devices if any(f["link"] == "alive" for f in d["firmware"])]
    full = [d for d in devices if best_full(d)]
    none = [d for d in devices if not d["firmware"]]
    lines = [
        "# Devices and their original firmware", "",
        "<!-- Written by tools/devices.py from devices.json. Change devices.json, not this file. -->", "",
        f"As of {data['as_of']}. This list says where original firmware can be found. "
        "It is not a list of packs: see the README for those.", "",
        f"- **{len(devices)}** devices looked into, and {len(data.get('not_researched', []))} more only named by custom firmware projects",
        f"- **{len(with_file)}** with at least one original firmware file whose link opened",
        f"- **{len(full)}** of these with a full package; the others only have updates or packages of unknown type",
        f"- **{len(none)}** where no original firmware was found",
        f"- **{sum(d['lineageos_official'] for d in devices)}** built officially by LineageOS", "",
        "## How to read it", "",
        "- **Newest** is the highest version found, even if it exists only as an update. "
        "**Full package** is the newest complete one whose link opened: an update alone cannot supply a pack.",
        "- \"Opens\" means the page or file listing answered. Unless a note says so, nothing was downloaded and the contents were not checked.",
        "- \"Third party\" means somebody other than the maker published the file. Whether it is unchanged is not proven.",
        "- A file date is the day the file was put online, not always the day of the release.",
        "- Everything was read on a page or listing, unless it is marked \"(inferred)\".", "",
    ]
    makers = []
    for device in devices:
        if device["maker"] not in makers:
            makers.append(device["maker"])
    lines += ["## Overview", ""]
    for maker in makers:
        lines += [f"### {maker}", "",
                  "| Device | Chip | System | Newest original firmware | Full package | Custom firmware | LineageOS |",
                  "|---|---|---|---|---|---|---|"]
        for d in (d for d in devices if d["maker"] == maker):
            new = "<br>".join(firmware_line(f) for f in newest(d)) or "none found"
            whole = {}
            for f in best_full(d):
                whole.setdefault(f["os"], f)
            packs = "<br>".join(f"[{cell(f['version'] or 'version not stated')}]({f['url']})"
                                + (f", {f['size']}" if f["size"] else "")
                                + (", third party" if f["publisher"] == "third-party" else "")
                                for f in whole.values()) or "none found"
            lineage = f"official (`{d['lineageos_codename']}`)" if d["lineageos_official"] else "no"
            lines.append(f"| [{cell(d['name'])}](#{d['id']}) | {cell(d['chip'])} | {SYSTEMS[d['system']]} | "
                         f"{new} | {packs} | {custom(d)} | {lineage} |")
        lines.append("")
    lines += ["## Not researched yet", "",
              "Custom firmware projects name these too. Nobody has looked for their original firmware, "
              "so this is not a finding that none exists.", "",
              "| Device | Chip | Custom firmware that names it |", "|---|---|---|"]
    for r in sorted(data.get("not_researched", []), key=lambda r: (r["kind"], r["name"].lower())):
        pc = " (handheld PC)" if r["kind"] == "pc" else ""
        lines.append(f"| {cell(r['name'])}{pc} | {cell(r['chip'] or 'not known')} | {cell(', '.join(r['custom_firmware']))} |")
    lines += ["", "## Details", ""]
    for d in devices:
        lines += [f'<a id="{d["id"]}"></a>', f"### {d['name']}", "", f"`{d['id']}`, {d['chip']}", ""]
        for f in d["firmware"]:
            lines.append(f"- {SYSTEMS[f['os']]}: {firmware_line(f)}."
                         + (f" [Page]({f['page']})." if f["page"] and f["page"] != f["url"] else "")
                         + (f" {f['note']}" if f["note"] else ""))
        if not d["firmware"]:
            lines.append("- No original firmware found.")
        if d["linux_firmware_source"]:
            lines.append(f"- Chip firmware for a Linux build: {d['linux_firmware_source']}")
        if d["note"]:
            lines.append(f"- Note: {d['note']}")
        lines.append("")
    return "\n".join(lines).rstrip("\n") + "\n"


def main():
    if len(sys.argv) != 2 or sys.argv[1] not in ("build", "check"):
        sys.exit(__doc__)
    data = json.loads(DATA.read_text(encoding="utf-8"))
    found = problems(data)
    if not found and sys.argv[1] == "build":
        TABLE.write_text(render(data), encoding="utf-8", newline="\n")
    elif not found and (not TABLE.exists() or TABLE.read_text(encoding="utf-8") != render(data)):
        found.append("DEVICES.md does not match devices.json: run python tools/devices.py build")
    if found:
        sys.exit("\n".join(found))
    print(f"{len(data['devices'])} devices, all good")


if __name__ == "__main__":
    main()
