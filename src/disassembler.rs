use std::io::Write;
use crate::format::*;

pub fn disassemble<W: Write>(nut: &NutFile, w: &mut W) -> std::io::Result<()> {
    let json = serde_json::to_string_pretty(nut).expect("JSON serialization failed");
    writeln!(w, "{json}")
}

