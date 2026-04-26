# DRAMAtical Murder NUT File Format — Reverse Engineering Summary

## Overview

The `.nut` files in DRAMAtical Murder (DMMd) are **compiled Squirrel 2.2.4 bytecode** wrapped in a custom container format used by the Diesel engine. The game uses `DMMd_en_Steam.exe` (32-bit PE, Squirrel 2.2.4 stable) to load and execute these files.

## File Format Structure

```
┌─────────────────────────────────────────────────┐
│ SCRP Header (18 bytes)                          │
├─────────────────────────────────────────────────┤
│ RIQS Section                                    │
│  ├─ Magic "RIQS" (u32 LE = 0x53514952)          │
│  ├─ Version = 1 (u32 LE)                        │
│  └─ TRAP-delimited serialized FunctionProto     │
│      └─ ...                                     │
├─────────────────────────────────────────────────┤
│ LIAT Footer (4 bytes)                           │
│  Magic "LIAT" (u32 LE = 0x5441494C)             │
└─────────────────────────────────────────────────┘
```

### SCRP Header (18 bytes)

| Offset | Size | Field | Value |
|--------|------|-------|-------|
| 0x00 | 4 | Magic | `"SCRP"` (0x50524353 LE) |
| 0x04 | 4 | Version | `0x00000010` (16) |
| 0x08 | 4 | field1 | `LIAT_offset - 12` (computed on write) |
| 0x0C | 4 | field2 | `field1 + 16` (computed on write) |
| 0x10 | 2 | unk | Always `0xFAFA` (64250) |

Where `LIAT_offset` is the offset in the file where the LIAT magic begins.
- `field1` encodes the position where the RIQS serialized data ends: `field1 + 12 = LIAT_offset`
- `field2 + 4` is the end of the known-good data; there may be trailing bytes after this (debug info, string tables, etc.)
- `field2` is always exactly 16 more than `field1`
- The game's runtime reader ignores the entire SCRP header; it reads `unk` (2 bytes = `0xFAFA`) directly, then RIQS+version+FunctionProto+LIAT
- `field1` and `field2` are **not stored** in the JSON intermediate representation — they are computed automatically during binary output

### Object Serialization Types

Objects in the stream use a 4-byte type tag followed by type-specific data:

| Type Tag | Constant | Description | Data |
|----------|----------|-------------|------|
| `0x1000001` | `OT_NULL` | Null value | None |
| `0x5000002` | `OT_INTEGER` | 32-bit signed int | u32 LE value |
| `0x5000004` | `OT_FLOAT` | 32-bit float | f32 LE bytes |
| `0x8000010` | `OT_STRING` | String | u32 LE length + UTF-8 data |

### TRAP Markers

`"TRAP"` (u32 LE = 0x50415254) is used as a **section delimiter** between different parts of the serialized FunctionProto.

### FunctionProto Serialization

The 8 count fields are stored as raw u32 values in the binary after the source/name section. They are **not stored in the JSON** — computed automatically from the data during assembly:

| Index | Variable | Derived From |
|-------|----------|--------------|
| `[0]` | v22 | `literals.len()` |
| `[1]` | v21 | `params.len()` |
| `[2]` | v20 | `locals.len()` — 20-byte records: u32 + object + object |
| `[3]` | v19 | `defaults.len()` — records: object + u32@16 + u32@8 + u32@12 |
| `[4]` | v17 | `instructions.len() / 8` — each 8 bytes |
| `[5]` | v16 | `lineinfos.len() / 4` — each 4 bytes |
| `[6]` | v15 | `extra_data.len() / 8` — each 8 bytes |
| `[7]` | v18 | `funcs.len()` |

### Function Layout (TRAP-delimited sections)

```
TRAP
  source (string Value)
  name (Value — null for anonymous)
TRAP
  counts[0..7] (8 × u32)
TRAP
  literals[counts[0]] (Value objects)
TRAP
  params[counts[1]] (Value objects)
TRAP
  locals[counts[2]] (each: u32 + Value + Value)
TRAP
  defaults[counts[3]] (each: Value + 3 × u32)
TRAP
  instructions[counts[4] × 8 bytes]
TRAP
  lineinfos[counts[5] × 4 bytes]
TRAP
  extra_data[counts[6] × 8 bytes]
TRAP
  inner_functions[counts[7]] (recursive FunctionProto)
  tail (6 bytes: u32 + u8 + u8) — NO closing TRAP!
```

## Key Reverse-Engineering Insights

### From IDA Pro (`DMMd_en_Steam.exe`)

- The NUT reader/writer functions are at `0x4188F0` (reader) and `0x418850` (writer) in the 32-bit PE
- `sub_418F80` reads the FunctionProto recursively
- `sub_418A50` writes it
- The 8 counts are read from `this + {9, 11, 13, 15, 17, 19, 21, 23}` (DWORD offsets in the internal FunctionProto struct)
- Instruction size is `counts[4] × 8` bytes (not 4!)
- Inner functions have **no closing TRAP** — they end with 6 bytes of tail data
- The tail consists of: `*(this+7)` as u32 + `*(this+8)` as u8 + `*(this+33)` as u8
- Source/name can be **null** (for anonymous inner closures), not just strings — this was a critical bug to fix

### Tail Fields (6 bytes)

The 6-byte tail at the end of each FunctionProto corresponds to three fields in the
Squirrel `SQFunctionProto` struct (offsets relative to struct base):

| Offset | Size | Field | Description |
|--------|------|-------|-------------|
| 28     | 4    | `_stacksize` | Maximum stack depth needed by the function (locals + temporaries) |
| 32     | 1    | `_bgenerator` | Boolean: 1 if function contains `yield` (is a generator), 0 otherwise |
| 33     | 1    | `_varparams` | Boolean: 1 if function uses `...` variadic arguments, 0 otherwise |

Empirical observations across 1330 NUT files:
- `_stacksize` varies from 1 to ~200+, correlates with function complexity
- `_bgenerator` is 0 for almost all functions (generators are rare)
- `_varparams` is typically 0, rarely 1 (seen on class constructors which accept any args)

> **Note**: The struct offset 28 corresponds to `this[7]` in the game's 32-bit DWORD-based
> struct layout. The standard Squirrel source places `_stacksize` at offset 24 and
> `_bgenerator` at offset 28, but the game's binary has the fields reordered with
> `_stacksize` at offset 28.

### Extra Data (count[6] × 8 bytes)

The `extra_data` section stores inline data at struct offset 96 (`this[24]`), immediately
after the header fields. Each record is 8 bytes:

```
struct {
    u32 position;   // instruction index or position marker
    u32 metadata;   // 4 bytes encoding opcode/scope info
};
```

The data appears to be related to per-opcode metadata or local variable scope
information. The `position` field typically increments from 0 and the final entry
often has the sentinel value `0x0000ff13`.

In the standard Squirrel VM, the equivalent structure would be the `_lineinfos` or
`_outervalues` arrays, but the game uses a compact 8-byte format instead of the
standard structures.

The extra data is stored **inline** in the struct's single malloc block — the
FunctionProto allocator (`sub_4174B0`) reserves space at `this[24]` for
`2 × count[6]` DWORDs before the literal/param/function/local/etc. array pointers.

### Why empty-string vs null matters

Inner functions have their `name` field as `OT_NULL`, not `OT_STRING` with length 0. Converting null to empty `String` then writing it back changes the output (null → zero-length string), breaking byte-perfection.

### TRAP boundary behavior

- Empty sections produce **two consecutive TRAPs** (end-of-previous + start-of-next)
- When a section has items: TRAP + data
- When a section is empty: TRAP + TRAP (immediately adjacent)
- Between consecutive items in the inner function list: NO TRAP — the child's tail flows directly into the next child's opening TRAP

## Tool Implementation

The `nut-tool` CLI is written in Rust with 3 subcommands:

- **`disasm`** — Reads binary .nut → outputs JSON (via serde)
- **`asm`** — Reads JSON → outputs binary .nut
- **`roundtrip`** — Reads .nut, parses, writes, compares

Key design decisions:
- Used **JSON** as the intermediate representation (avoiding text-format parsing issues)
- Preserved raw byte arrays for instructions, lineinfos, extra_data, and tail
- Used `Value` enum for all fields (source, name, etc.) to distinguish null vs empty string
- The `tail` field includes the LIAT magic and any trailing padding bytes

## Test Results

All **573 NUT files** in `script.npk-unpacked/` pass byte-perfect round-trip on both binary (parse→write) and JSON (disassemble→assemble) pipelines.
