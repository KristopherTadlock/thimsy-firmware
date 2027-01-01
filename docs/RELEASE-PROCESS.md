# Release process

Decided 2026-12-29: host the whole original firmware archive per firmware,
one GitHub release each, split into parts to get around GitHub's 2 GiB
release-asset limit. Every decision is auditable. The most straightforward,
easily verifiable, easily up-to-date firmwares come first.

## Order of work

1. Maker-hosted, full package, direct file, versioned listing that can be
   re-checked for "newest" (official GitHub release repos, maker download
   pages with a version list).
2. Maker-hosted full package via a file-hosting link or maker page that must
   be resolved to a direct file.
3. Update-only newest where the full chain is sourceable and provable.
4. Third-party-hosted only with maker checksum/signature proof of unchanged
   contents.
5. Later lane: online-only, dead/refused/unopened links that fail
   verification, nothing found, not researched. An older version is never
   published as the newest.

## Per-firmware verification (all of it recorded)

- **Latest:** re-check the maker's own listing (release list or firmware
  page) on the verification date; record what was checked, the newest
  version seen there, and the date (America/Los_Angeles). If a newer version
  exists than the device list records, use the newer one and note the
  correction. If "newest" cannot be established, the device waits in the
  later lane. Source asset names, sizes and digests are re-fetched
  immediately before download and must match the verification record;
  mutable channels (a tag overwritten per release) are recorded with asset
  ids and upload dates.
- **Source:** original URL, the page it was found on, publisher (maker or
  third party), and retrieval date.
- **Integrity:** sha256 and byte size of the downloaded original, compared
  with the maker/source-published checksum or source asset digest when
  available; where none is published, that is stated and the size is matched
  against the source listing. Archive contents are listed (names only) to
  confirm device/version identity where the format allows. Nothing from an
  archive is extracted for publication or executed.
- **Variants:** every firmware variant in the source release (card sizes,
  ADB-root builds, update and delta packages) is included and labelled,
  except non-firmware assets such as SDKs, which are recorded as excluded
  with the reason.
- **Split:** files over 1,900 MiB are split into parts of at most 1,900 MiB
  named `<file>.part001`, `.part002`, and so on, with sha256 per part and
  for the reassembled whole. Reassembly is plain concatenation in part
  order. Files at or under the part size ship whole.
- **Release:** tag `<device-id>/<os>-<version-slug>`, title
  `<Device name> — <OS> <version>`, assets are the whole files or parts
  plus `SHA256SUMS.txt` and `provenance.json`. Generic source filenames
  (for example `32G.img.xz`) are prefixed with the device and version in
  the release asset name only; the original filename is documented and the
  bytes are unchanged. Release notes carry the source, the
  latest-verification method and date, the integrity verification, and
  reassembly instructions where split.
- **Repo documentation:** `manifest.json` (machine-readable, one entry per
  release with the same provenance fields) and `RELEASES.md` (human table),
  updated in a pull request per batch.

## Hard rules

- No executing firmware or archive contents; listing and hashing only.
- No ROMs/BIOS are published to this repo (owner decision 2026-12-31).
  Linux card images are contents-gated (full file listing of every
  partition); BIOS/ROM files found are noted in provenance and removed
  from a copy of the image (data blocks zeroed before removal, filesystem
  checked clean, partition table and untouched partitions byte-identical,
  listing diff = only the removed files, gate re-run 0), and the release
  is labelled MODIFIED with original/modified hashes recorded. The
  unmodified original stays on the laptop only. A published release found
  to contain ROMs/BIOS is deleted and replaced by a modified release,
  documented in manifest.json `removed_releases`.
- No publishing when latest or integrity cannot be verified; the device
  waits in the later lane with the reason recorded.
- A published release is never silently changed; a correction is a new
  release with the reason documented.
