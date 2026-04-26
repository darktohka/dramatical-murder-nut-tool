# dramatical-murder-nut-tool

Disassembler and reassembler for **Squirrel 2.2.4** bytecode (`.nut` files) used by **DRAMAtical Murder**'s Diesel engine.

Can be used to translate **DRAMAtical Murder**.

## CLI

```
nut-tool disasm    <input.nut>  [output.json]    Disassemble .nut to JSON
nut-tool asm       <input.json> [output.nut]     Assemble JSON back to .nut binary
nut-tool roundtrip <input.nut>                   Round-trip test (parse -> write, compare)
```

## Extracting & repacking NUT files

NUT files are packed inside `script.npk`. Use [NPK3Tool](https://github.com/marcussacana/MwareStuff):

```sh
# Extract
dotnet NPK3Tool.dll -GM 9 ../script.npk

# Repack
dotnet NPK3Tool.dll -GM 9 -r ../script.npk-unpacked ../script.npk
```
