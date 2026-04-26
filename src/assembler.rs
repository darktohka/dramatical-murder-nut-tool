use crate::format::*;

pub fn assemble(json_text: &str) -> Result<NutFile, String> {
    serde_json::from_str(json_text).map_err(|e| format!("JSON parse error: {e}"))
}
