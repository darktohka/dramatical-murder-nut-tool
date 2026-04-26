use crate::format::*;

pub fn write_nut(nut: &NutFile) -> Vec<u8> {
    let mut buf = Vec::new();
    write_function(nut, &mut buf, true);
    buf
}

fn write_function(nut: &NutFile, buf: &mut Vec<u8>, top_level: bool) {
    if top_level {
        buf.extend_from_slice(&SCRP_MAGIC.to_le_bytes());
        buf.extend_from_slice(&nut.scrp.version.to_le_bytes());
        buf.extend_from_slice(&nut.scrp.field1.to_le_bytes());
        buf.extend_from_slice(&nut.scrp.field2.to_le_bytes());
        buf.extend_from_slice(&nut.scrp.unk.to_le_bytes());
        buf.extend_from_slice(&RIQS_MAGIC.to_le_bytes());
        buf.extend_from_slice(&1u32.to_le_bytes());
    }

    buf.extend_from_slice(&TRAP_MAGIC.to_le_bytes());

    write_value(&nut.source, buf);
    write_value(&nut.name, buf);

    buf.extend_from_slice(&TRAP_MAGIC.to_le_bytes());

    for &c in &nut.counts {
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

    buf.extend_from_slice(&nut.extra_data);

    buf.extend_from_slice(&TRAP_MAGIC.to_le_bytes());

    for func in &nut.funcs {
        write_function(func, buf, false);
    }

    buf.extend_from_slice(&nut.tail);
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
