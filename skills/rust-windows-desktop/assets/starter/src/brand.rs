//! Window icon: `assets/icon.png` (256 px, made by `scripts/make_icons.py`) decoded to RGBA for tao.
//! The exe/Start-menu icon is separate: it comes from `assets/icon.ico` via Dioxus.toml.

use dioxus::desktop::tao::window::Icon;

const ICON_PNG: &[u8] = include_bytes!("../assets/icon.png");

/// Decode a PNG into straight RGBA8 `(width, height, bytes)`.
pub fn decode_rgba(png_bytes: &[u8]) -> Option<(u32, u32, Vec<u8>)> {
    let mut decoder = png::Decoder::new(png_bytes);
    decoder.set_transformations(png::Transformations::EXPAND);
    let mut reader = decoder.read_info().ok()?;
    let mut buf = vec![0; reader.output_buffer_size()];
    let info = reader.next_frame(&mut buf).ok()?;
    buf.truncate(info.buffer_size());
    let rgba = match info.color_type {
        png::ColorType::Rgba => buf,
        png::ColorType::Rgb => buf
            .as_chunks::<3>()
            .0
            .iter()
            .flat_map(|p| [p[0], p[1], p[2], 255])
            .collect(),
        _ => return None,
    };
    Some((info.width, info.height, rgba))
}

pub fn window_icon() -> Option<Icon> {
    let (w, h, rgba) = decode_rgba(ICON_PNG)?;
    Icon::from_rgba(rgba, w, h).ok()
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn icon_decodes_to_rgba() {
        let (w, h, rgba) = decode_rgba(ICON_PNG).expect("decodes");
        assert_eq!((w, h), (256, 256));
        assert_eq!(rgba.len(), 256 * 256 * 4);
        assert_eq!(rgba[3], 0, "corner is transparent (rounded square)");
        let centre = (128 * 256 + 128) * 4 + 3;
        assert_eq!(rgba[centre], 255, "centre is opaque");
        assert!(window_icon().is_some());
    }

    #[test]
    fn garbage_is_rejected() {
        assert!(decode_rgba(b"not a png").is_none());
    }
}
