# Asset manifest

Keep one metadata record per imported animation or effect. Do not place third-party source images in this folder unless their licence has been checked and permits the intended storage and distribution.

Recommended fields:

- `asset_id`: stable lowercase identifier.
- `display_name`: human-readable name.
- `asset_type`: character, effect, UI, tileset, or other.
- `source_pack`: exact pack title and version.
- `source_author`: credited creator.
- `source_url`: official source page.
- `license_url`: exact licence text/page.
- `license_status`: verified, restricted, or needs-review.
- `permitted_use_notes`: concise notes from the licence.
- `source_file_name`: local source filename; do not assume it is stored in Git.
- `source_dimensions`: width and height in pixels.
- `frame_size`: width and height per frame.
- `frame_count`: number of frames.
- `fps`: intended playback rate.
- `anchor`: feet/baseline position within a frame.
- `game_destination`: intended atlas or asset path.
- `attribution_text`: exact required credit.
- `sha256`: checksum of the imported file, when an import is approved.

Never mark a licence as verified based only on a marketplace thumbnail or a filename. Record the exact licence source.
