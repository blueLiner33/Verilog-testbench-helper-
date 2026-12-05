# vtbc: SystemVerilog Test Bench Starter Generator

A command-line tool that reads a SystemVerilog (SV) design file and auto-generates the starting skeleton of a test bench for it.

---

## Table of Contents

- [Project Introduction](#project-introduction)
- [Inputs and Outputs](#inputs-and-outputs)
- [Installation](#installation)
- [Usage](#usage)
- [Command-Line Options](#command-line-options)
- [Examples](#examples)
  - [Example 1: Counter](#example-1-counter)
  - [Example 2: Full Adder](#example-2-full-adder)
- [Author](#author)

---

## Project Introduction

SystemVerilog is a hardware description language (HDL). An HDL describes how a physical device, such as a computer chip, is laid out inside the silicon. After a SystemVerilog design has been written, it needs to be verified using a **test bench**: a separate program that supplies inputs (and checks expected outputs) for a simulation of the design under test.

Much of the code in a test bench is repetitive or follows a predictable format, such as declaring signals that match the design's ports, instantiating the design, and setting up waveform dumping. This tool automates that boilerplate so you can skip straight to writing the interesting part of your test bench.

**Who is this for?** Anyone writing a large amount of Verilog/SystemVerilog who also needs to write test benches for it. Generating the repetitive portion automatically reduces the time spent on each module.

---

## Inputs and Outputs

| | Description |
|---|---|
| **Input** | A properly formatted SystemVerilog (`.sv`) file that is *not* a test bench |
| **Output** | A properly formatted starting point for a SystemVerilog test bench of the input design |

The generated test bench is written to `tb_<input file name>.sv` by default. A range of command-line flags lets you customize the output; each flag contributes individually to the final result.

---

## Installation

This project is run with [uv](https://docs.astral.sh/uv/).

```bash
git clone <your-repo-url>
cd <your-repo-folder>
```

> Replace `<your-repo-url>` and `<your-repo-folder>` with your repository's details.

---

## Usage

```bash
uv run vtbc.py <filename> [options]
```

To see every available option:

```bash
uv run vtbc.py test_verilog.sv --help
```

Full usage line:

```text
usage: vtbc [-h] [--version] [--tbn] [--output OUTPUT] [--time TIME]
            [--precision PRECISION] [--testc] [--log]
            filename
```

---

## Command-Line Options

**Positional arguments**

| Argument | Description |
|---|---|
| `filename` | Input file to process |

**Optional arguments**

| Flag | Description |
|---|---|
| `-h`, `--help` | Show the help message and exit |
| `--version` | Show the program's version number and exit |
| `--tbn` | Adds `tb` to every variable |
| `--output OUTPUT`, `-o OUTPUT` | Specify the output filename. Defaults to `tb_<your file name>`. The `.sv` extension is added automatically |
| `--time TIME`, `-ti TIME` | Adds `time_unit` variables. The value following the flag sets the time scale and must be a number followed by a unit: `s`, `ms`, `us`, `ns`, `ps`, or `fs` |
| `--precision PRECISION`, `-p PRECISION` | Adds `precision` variables. The value following the flag sets the time precision. Possible options: `s`, `ms`, `us`, `ps`, or `fs` |
| `--testc`, `--tc` | Adds variables for tracking test cases and how many pass versus how many do not |
| `--log`, `-l` | Displays all arguments passed into the parser and the data in the file |

---

## Examples

Both examples below were generated with **no flags selected**.

### Example 1: Counter

**Input**

```systemverilog
module counter(
    input logic clk,
    input logic rst_n,
    output logic [2:0] count
);

always_ff @(posedge clk, negedge rst_n) begin

    if (!rst_n) begin
        count <= 3'd0;
    end else begin
        count <= count + 3'd1;
    end
end
endmodule
```

**Output**

```systemverilog
module tb_test_verilog();
    logic clk;
    logic rst_n;
    logic [2:0] count;

test_verilog DUT(.*);

    initial begin
        $dumpfile("waveform.fst");
        $dumpvars;

    end
endmodule
```

### Example 2: Full Adder

**Input**

```systemverilog
module full_adder(
    input logic a,
    input logic b,
    input logic cin,
    output logic s,
    output logic cout
);

    assign s = ((a^b) ^ cin);
    assign cout = (a & b) | ((a ^ b) & cin);

endmodule
```

**Output**

```systemverilog
module tb_test_verilog();
    logic a;
    logic b;
    logic cin;
    logic s;
    logic cout;

test_verilog DUT(.*);

    initial begin
        $dumpfile("waveform.fst");
        $dumpvars;

    end
endmodule
```

---

## Author

Your Name · [GitHub](https://github.com/your-username)
