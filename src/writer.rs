use crate::format::*;

pub fn write_nut(nut: &NutFile) -> Vec<u8> {
    let mut body = Vec::new();
    write_function_body(nut, &mut body);

    // body = funcproto + tail(6), WITHOUT LIAT. LIAT is in footer.
    // LIAT_offset = SCRP_HDR(18) + RIQS(4) + ver(4) + body.len() = 26 + body.len()
    let field1 = 14 + body.len() as u32;
    let field2 = field1 + 16;

    let mut buf = Vec::new();

    buf.extend_from_slice(&SCRP_MAGIC.to_le_bytes());
    buf.extend_from_slice(&nut.scrp.version.to_le_bytes());
    buf.extend_from_slice(&field1.to_le_bytes());
    buf.extend_from_slice(&field2.to_le_bytes());
    buf.extend_from_slice(&nut.scrp.unk.to_le_bytes());

    buf.extend_from_slice(&RIQS_MAGIC.to_le_bytes());
    buf.extend_from_slice(&1u32.to_le_bytes());

    buf.extend_from_slice(&body);
    buf.extend_from_slice(&nut.footer);
    buf
}

fn write_function_body(nut: &NutFile, buf: &mut Vec<u8>) {
    let counts = [
        nut.literals.len() as u32,
        nut.params.len() as u32,
        nut.locals.len() as u32,
        nut.defaults.len() as u32,
        nut.instructions.len() as u32 / 8,
        nut.lineinfos.len() as u32 / 4,
        nut.extra_data.len() as u32,
        nut.funcs.len() as u32,
    ];

    buf.extend_from_slice(&TRAP_MAGIC.to_le_bytes());

    write_value(&nut.source, buf);
    write_value(&nut.name, buf);

    buf.extend_from_slice(&TRAP_MAGIC.to_le_bytes());

    for &c in &counts {
        buf.extend_from_slice(&c.to_le_bytes());
    }

    buf.extend_from_slice(&TRAP_MAGIC.to_le_bytes());

    for lit in &nut.literals {
        write_value(lit, buf);
    }

    buf.extend_from_slice(&TRAP_MAGIC.to_le_bytes());

    for p in &nut.params {
        write_value(p, buf);
    }

    buf.extend_from_slice(&TRAP_MAGIC.to_le_bytes());

    for l in &nut.locals {
        buf.extend_from_slice(&l.stack_offset.to_le_bytes());
        write_value(&l.name, buf);
        write_value(&l.type_info, buf);
    }

    buf.extend_from_slice(&TRAP_MAGIC.to_le_bytes());

    for d in &nut.defaults {
        write_value(&d.expr, buf);
        buf.extend_from_slice(&d.val1.to_le_bytes());
        buf.extend_from_slice(&d.val2.to_le_bytes());
        buf.extend_from_slice(&d.val3.to_le_bytes());
    }

    buf.extend_from_slice(&TRAP_MAGIC.to_le_bytes());

    buf.extend_from_slice(&nut.instructions);

    buf.extend_from_slice(&TRAP_MAGIC.to_le_bytes());

    buf.extend_from_slice(&nut.lineinfos);

    buf.extend_from_slice(&TRAP_MAGIC.to_le_bytes());

    for rec in &nut.extra_data {
        buf.extend_from_slice(&rec.position.to_le_bytes());
        buf.extend_from_slice(&rec.metadata.to_le_bytes());
    }

    buf.extend_from_slice(&TRAP_MAGIC.to_le_bytes());

    for func in &nut.funcs {
        write_function_body(func, buf);
    }

    // Write tail: _stacksize (u32) + _bgenerator (u8) + _varparams (u8)
    buf.extend_from_slice(&nut.tail.stacksize.to_le_bytes());
    buf.push(nut.tail.bgenerator as u8);
    buf.push(nut.tail.varparams as u8);
}

fn write_value(val: &Value, buf: &mut Vec<u8>) {
    buf.extend_from_slice(&val.type_tag().to_le_bytes());
    match val {
        Value::Null => {}
        Value::Integer(v) => buf.extend_from_slice(&v.to_le_bytes()),
        Value::Float(v) => buf.extend_from_slice(&v.to_bits().to_le_bytes()),
        Value::String(s) => {
            buf.extend_from_slice(&(s.len() as u32).to_le_bytes());
            buf.extend_from_slice(s.as_bytes());
        }
    }
}
