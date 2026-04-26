use serde::{Serialize, Deserialize};

pub const SCRP_MAGIC: u32 = 0x50524353;
pub const RIQS_MAGIC: u32 = 0x53514952;
pub const LIAT_MAGIC: u32 = 0x5441494C;
pub const TRAP_MAGIC: u32 = 0x50415254;

pub const OT_NULL: u32 = 0x1000001;
pub const OT_INTEGER: u32 = 0x5000002;
pub const OT_FLOAT: u32 = 0x5000004;
pub const OT_STRING: u32 = 0x8000010;

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct ScrpHdr {
    pub version: u32,
    pub unk: u16,
}

/// 6-byte tail at the end of every Squirrel FunctionProto
///
/// Maps to struct offsets in `DMMd_en_Steam.exe`'s SQFunctionProto:
/// - `stacksize`  (u32 at offset 28):  maximum stack depth (locals + temporaries)
/// - `bgenerator` (u8  at offset 32):  1 if function contains `yield`
/// - `varparams`  (u8  at offset 33):  1 if function uses `...` variadic args
#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct TailInfo {
    pub stacksize: u32,
    pub bgenerator: bool,
    pub varparams: bool,
}

/// One 8-byte entry in the `extra_data` section.
///
/// Stored inline in the FunctionProto at struct offset 96 (`this[24]`).
/// Each record holds an instruction-position marker and 4 bytes of metadata
/// (likely related to local variable scopes or line/opcode info).
#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct ExtraRecord {
    pub position: u32,
    pub metadata: u32,
}

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct NutFile {
    pub scrp: ScrpHdr,
    pub source: Value,
    pub name: Value,
    pub literals: Vec<Value>,
    pub params: Vec<Value>,
    pub locals: Vec<LocalRecord>,
    pub defaults: Vec<DefaultRecord>,
    pub instructions: Vec<u8>,
    pub lineinfos: Vec<u8>,
    pub funcs: Vec<NutFile>,
    pub extra_data: Vec<ExtraRecord>,
    pub tail: TailInfo,
    /// LIAT magic + any trailing padding bytes (empty for inner funcs)
    pub footer: Vec<u8>,
}

#[derive(Debug, Clone, Serialize, Deserialize)]
pub enum Value {
    Null,
    Integer(i32),
    Float(f32),
    String(String),
}

impl Value {
    pub fn type_tag(&self) -> u32 {
        match self {
            Value::Null => OT_NULL,
            Value::Integer(_) => OT_INTEGER,
            Value::Float(_) => OT_FLOAT,
            Value::String(_) => OT_STRING,
        }
    }
}

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct LocalRecord {
    pub stack_offset: u32,
    pub name: Value,
    pub type_info: Value,
}

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct DefaultRecord {
    pub expr: Value,
    pub val1: u32,
    pub val2: u32,
    pub val3: u32,
}
