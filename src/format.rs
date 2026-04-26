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
    pub field1: u32,
    pub field2: u32,
    pub unk: u16,
}

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct NutFile {
    pub scrp: ScrpHdr,
    pub source: Value,
    pub name: Value,
    pub counts: Vec<u32>,
    pub literals: Vec<Value>,
    pub params: Vec<Value>,
    pub locals: Vec<LocalRecord>,
    pub defaults: Vec<DefaultRecord>,
    pub instructions: Vec<u8>,
    pub lineinfos: Vec<u8>,
    pub funcs: Vec<NutFile>,
    pub extra_data: Vec<u8>,
    pub tail: Vec<u8>,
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
