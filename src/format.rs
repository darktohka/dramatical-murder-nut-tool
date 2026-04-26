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

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct TailInfo {
    pub stacksize: u32,
    pub bgenerator: bool,
    pub varparams: bool,
}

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
    pub instructions: Vec<Instruction>,
    pub lineinfos: Vec<u8>,
    pub funcs: Vec<NutFile>,
    pub extra_data: Vec<ExtraRecord>,
    pub tail: TailInfo,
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

/// One Diesel engine instruction slot (8 bytes).
///
/// Each instruction is exactly 8 bytes. The `op` byte determines what
/// operation this instruction performs. The meaning of `arg0..arg3`
/// depends on `op` — different opcodes interpret the 4 argument bytes
/// differently (some may use only a subset).
///
/// Layout of the 8-byte slot:
/// ```text
/// [0..3]  arg1  (i32 LE) — primary operand (literal index, offset, flags, etc.)
/// [4]     op    (u8)     — Diesel script opcode
/// [5]     arg0  (u8)     — secondary operand (per-opcode meaning)
/// [6]     arg2  (u8)     — tertiary operand
/// [7]     arg3  (u8)     — quaternary operand
/// ```
///
/// This is NOT the standard Squirrel 2.2.4 SQInstruction struct — it's a
/// custom Diesel engine instruction format that reuses the same 8-byte
/// container. The dispatch function at `0x4129C0` in DMMd_en_Steam.exe
/// handles opcodes 0-61 via a jump table at `0x414E94`. Opcodes >= 62
/// are silently skipped (treated as NOPs).
#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct Instruction {
    pub op: u8,
    pub arg0: u8,
    pub arg1: i32,
    pub arg2: u8,
    pub arg3: u8,
}

impl Instruction {
    pub fn encode(&self) -> [u8; 8] {
        let mut buf = [0u8; 8];
        buf[0..4].copy_from_slice(&self.arg1.to_le_bytes());
        buf[4] = self.op;
        buf[5] = self.arg0;
        buf[6] = self.arg2;
        buf[7] = self.arg3;
        buf
    }

    pub fn decode(bytes: &[u8; 8]) -> Instruction {
        let arg1 = i32::from_le_bytes(bytes[0..4].try_into().unwrap());
        Instruction {
            op: bytes[4],
            arg0: bytes[5],
            arg1,
            arg2: bytes[6],
            arg3: bytes[7],
        }
    }
}
