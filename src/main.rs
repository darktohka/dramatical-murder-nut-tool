use std::fs;
use std::io::Write;
use clap::{Parser, Subcommand};

mod format;
mod parser;
mod writer;
mod disassembler;
mod assembler;

#[derive(Parser)]
#[command(name = "nut-tool", about = "DRAMAtical Murder NUT disassembler/reassembler")]
struct Cli {
    #[command(subcommand)]
    command: Commands,
}

#[derive(Subcommand)]
enum Commands {
    /// Disassemble a .nut binary to text assembly format
    Disasm {
        /// Input .nut file
        input: String,
        /// Output text file (default: stdout)
        output: Option<String>,
    },
    /// Assemble text assembly format back to .nut binary
    Asm {
        /// Input text assembly file
        input: String,
        /// Output .nut file (default: stdout)
        output: Option<String>,
    },
    /// Round-trip test: disassemble then reassemble and compare
    Roundtrip {
        /// Input .nut file
        input: String,
    },
}

fn main() {
    let cli = Cli::parse();

    match cli.command {
        Commands::Disasm { input, output } => {
            let data = fs::read(&input).expect("Failed to read input file");
            let nut = parser::parse_nut(&data);
            let mut buf: Vec<u8> = Vec::new();
            disassembler::disassemble(&nut, &mut buf).expect("Disassembly failed");
            let text = String::from_utf8_lossy(&buf);
            if let Some(out_path) = output {
                fs::write(&out_path, &*text).expect("Failed to write output");
            } else {
                print!("{text}");
            }
        }
        Commands::Asm { input, output } => {
            let text = fs::read_to_string(&input).expect("Failed to read input");
            let nut = assembler::assemble(&text).expect("Assembly failed");
            let out_data = writer::write_nut(&nut);
            if let Some(out_path) = output {
                fs::write(&out_path, &out_data).expect("Failed to write output");
            } else {
                std::io::stdout().write_all(&out_data).expect("Failed to write to stdout");
            }
        }
        Commands::Roundtrip { input } => {
            let original = fs::read(&input).expect("Failed to read input file");
            let nut = parser::parse_nut(&original);
            let mut disasm_buf: Vec<u8> = Vec::new();
            disassembler::disassemble(&nut, &mut disasm_buf).expect("Disassembly failed");

            let reassembled = writer::write_nut(&nut);

            if original == reassembled {
                println!("OK: {} - byte-perfect round-trip", input);
            } else {
                println!("FAIL: {} - MISMATCH!", input);
                println!("  Original size: {} bytes", original.len());
                println!("  Reassembled size: {} bytes", reassembled.len());
                for i in 0..original.len().min(reassembled.len()) {
                    if original[i] != reassembled[i] {
                        println!("  First diff at offset {i:#x}: orig={:02x} new={:02x}", original[i], reassembled[i]);
                        break;
                    }
                }
            }
        }
    }
}
