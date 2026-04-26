use crate::format::*;

fn read_u32(data: &[u8], pos: &mut usize) -> u32 {
    let v = u32::from_le_bytes(data[*pos..*pos+4].try_into().unwrap());
    *pos += 4;
    v
}

fn read_u16(data: &[u8], pos: &mut usize) -> u16 {
    let v = u16::from_le_bytes(data[*pos..*pos+2].try_into().unwrap());
    *pos += 2;
    v
}

fn read_value(data: &[u8], pos: &mut usize) -> Value {
    let tag = read_u32(data, pos);
    match tag {
        OT_NULL => Value::Null,
        OT_INTEGER => {
            let v = read_u32(data, pos);
            Value::Integer(v as i32)
        }
        OT_FLOAT => {
            let v = f32::from_le_bytes(data[*pos..*pos+4].try_into().unwrap());
            *pos += 4;
            Value::Float(v)
        }
        OT_STRING => {
            let len = read_u32(data, pos) as usize;
            let s = String::from_utf8_lossy(&data[*pos..*pos+len]).to_string();
            *pos += len;
            Value::String(s)
        }
        _ => panic!("Unknown object type tag: {tag:#x} at offset {:#x}", *pos - 4),
    }
}

fn expect_trap(data: &[u8], pos: &mut usize) {
    if *pos + 4 > data.len() {
        panic!("Unexpected EOF looking for TRAP at {:#x}", *pos);
    }
    let v = read_u32(data, pos);
    if v != TRAP_MAGIC {
        panic!("Expected TRAP marker at {:#x}, got {v:#x}", *pos - 4);
    }
}

pub fn parse_nut(data: &[u8]) -> NutFile {
    let mut pos = 0;

    assert_eq!(read_u32(data, &mut pos), SCRP_MAGIC, "Bad SCRP magic");
    let version = read_u32(data, &mut pos);
    let _field1 = read_u32(data, &mut pos); // computed during write
    let _field2 = read_u32(data, &mut pos); // computed during write
    let unk = read_u16(data, &mut pos);
    let scrp = ScrpHdr { version, unk };

    assert_eq!(read_u32(data, &mut pos), RIQS_MAGIC, "Bad RIQS magic");
    let _riqs_ver = read_u32(data, &mut pos);

    let nut = parse_function(data, &mut pos);

    // LIAT footer + any trailing bytes
    let mut footer = Vec::new();
    if pos + 4 <= data.len() {
        let end = read_u32(data, &mut pos);
        assert_eq!(end, LIAT_MAGIC, "Bad LIAT magic at end");
        footer.extend_from_slice(&LIAT_MAGIC.to_le_bytes());
    }
    if pos < data.len() {
        footer.extend_from_slice(&data[pos..]);
    }

    NutFile { scrp, footer, ..nut }
}

pub fn parse_function(data: &[u8], pos: &mut usize) -> NutFile {
    expect_trap(data, pos);

    let source = read_value(data, pos);
    let name = read_value(data, pos);

    expect_trap(data, pos);

    let counts: Vec<u32> = (0..8).map(|_| read_u32(data, pos)).collect();

    expect_trap(data, pos);

    let literals: Vec<Value> = (0..counts[0]).map(|_| read_value(data, pos)).collect();

    expect_trap(data, pos);

    let params: Vec<Value> = (0..counts[1]).map(|_| read_value(data, pos)).collect();

    expect_trap(data, pos);

    let mut locals = Vec::new();
    for _ in 0..counts[2] {
        let stack_offset = read_u32(data, pos);
        let name = read_value(data, pos);
        let type_info = read_value(data, pos);
        locals.push(LocalRecord { stack_offset, name, type_info });
    }

    expect_trap(data, pos);

    let mut defaults = Vec::new();
    for _ in 0..counts[3] {
        let expr = read_value(data, pos);
        let val1 = read_u32(data, pos);
        let val2 = read_u32(data, pos);
        let val3 = read_u32(data, pos);
        defaults.push(DefaultRecord { expr, val1, val2, val3 });
    }

    expect_trap(data, pos);

    let instr_size = counts[4] as usize * 8;
    let instructions = data[*pos..*pos+instr_size].to_vec();
    *pos += instr_size;

    expect_trap(data, pos);

    let line_size = counts[5] as usize * 4;
    let lineinfos = data[*pos..*pos+line_size].to_vec();
    *pos += line_size;

    expect_trap(data, pos);

    let mut extra_data = Vec::with_capacity(counts[6] as usize);
    for _ in 0..counts[6] {
        let position = read_u32(data, pos);
        let metadata = read_u32(data, pos);
        extra_data.push(ExtraRecord { position, metadata });
    }

    expect_trap(data, pos);

    let mut funcs = Vec::new();
    for _ in 0..counts[7] {
        funcs.push(parse_function(data, pos));
    }

    // Each function ends with 6 bytes: _stacksize (u32) + _bgenerator (u8) + _varparams (u8)
    let stacksize = read_u32(data, pos);
    let bgenerator = if *pos < data.len() { let v = data[*pos]; *pos += 1; v != 0 } else { false };
    let varparams = if *pos < data.len() { let v = data[*pos]; *pos += 1; v != 0 } else { false };

    let tail = TailInfo {
        stacksize,
        bgenerator,
        varparams,
    };

    NutFile {
        scrp: ScrpHdr { version: 0, unk: 0 },
        source, name, literals, params, locals, defaults,
        instructions, lineinfos, extra_data, funcs, tail,
        footer: Vec::new(),
    }
}
