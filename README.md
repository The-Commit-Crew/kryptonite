# Kryptonite

### Secure EdgeAI and post-quantum cryptographic transceiver on two Basys 3 FPGAs.

![Verilog](https://img.shields.io/badge/Verilog-2E5E8C?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI%2BPHBhdGggZmlsbD0id2hpdGUiIGZpbGwtcnVsZT0iZXZlbm9kZCIgZD0iTTkgMWgydjNoMlYxaDJ2M2gxYTQgNCAwIDAgMSA0IDR2MWgzdjJoLTN2MmgzdjJoLTN2MWE0IDQgMCAwIDEtNCA0aC0xdjNoLTJ2LTNoLTJ2M0g5di0zSDhhNCA0IDAgMCAxLTQtNHYtMUgxdi0yaDN2LTJIMVY5aDNWOGE0IDQgMCAwIDEgNC00aDFWMXptLTEgN3Y4aDhWOEg4eiIvPjwvc3ZnPg%3D%3D&logoColor=white)
![SystemVerilog](https://img.shields.io/badge/SystemVerilog-6A4C93?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI%2BPHBhdGggZmlsbD0id2hpdGUiIGZpbGwtcnVsZT0iZXZlbm9kZCIgZD0iTTkgMWgydjNoMlYxaDJ2M2gxYTQgNCAwIDAgMSA0IDR2MWgzdjJoLTN2MmgzdjJoLTN2MWE0IDQgMCAwIDEtNCA0aC0xdjNoLTJ2LTNoLTJ2M0g5di0zSDhhNCA0IDAgMCAxLTQtNHYtMUgxdi0yaDN2LTJIMVY5aDNWOGE0IDQgMCAwIDEgNC00aDFWMXptLTEgN3Y4aDhWOEg4eiIvPjwvc3ZnPg%3D%3D&logoColor=white)
![VHDL](https://img.shields.io/badge/VHDL-8B2F39?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI%2BPHBhdGggZmlsbD0id2hpdGUiIGZpbGwtcnVsZT0iZXZlbm9kZCIgZD0iTTkgMWgydjNoMlYxaDJ2M2gxYTQgNCAwIDAgMSA0IDR2MWgzdjJoLTN2MmgzdjJoLTN2MWE0IDQgMCAwIDEtNCA0aC0xdjNoLTJ2LTNoLTJ2M0g5di0zSDhhNCA0IDAgMCAxLTQtNHYtMUgxdi0yaDN2LTJIMVY5aDNWOGE0IDQgMCAwIDEgNC00aDFWMXptLTEgN3Y4aDhWOEg4eiIvPjwvc3ZnPg%3D%3D&logoColor=white)
![Vivado](https://img.shields.io/badge/AMD_Vivado-ED1C24?style=for-the-badge&logo=amd&logoColor=white)
![Basys 3 FPGA](https://img.shields.io/badge/Basys_3_FPGA-1F6F43?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI%2BPHBhdGggZmlsbD0id2hpdGUiIGZpbGwtcnVsZT0iZXZlbm9kZCIgZD0iTTkgMWgydjNoMlYxaDJ2M2gxYTQgNCAwIDAgMSA0IDR2MWgzdjJoLTN2MmgzdjJoLTN2MWE0IDQgMCAwIDEtNCA0aC0xdjNoLTJ2LTNoLTJ2M0g5di0zSDhhNCA0IDAgMCAxLTQtNHYtMUgxdi0yaDN2LTJIMVY5aDNWOGE0IDQgMCAwIDEgNC00aDFWMXptLTEgN3Y4aDhWOEg4eiIvPjwvc3ZnPg%3D%3D&logoColor=white)
<br>
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)

Kryptonite sends encrypted messages between two Basys 3 boards. You write a message either by drawing digits with a mouse, which an on-chip neural network recognises, or by typing on a keyboard. The message is encrypted in hardware with ML-KEM (Kyber) lattice cryptography, sent over a UART link that resends lost packets, decrypted on the other board and revealed with particle effects. Both boards run the same bitstream, and a start-up menu picks each board's role.

![Two Basys 3 boards running Kryptonite](docs/images/two_boards.jpg)

**EE2026 Digital Design, NUS**<br>
**Team S2_11 | Semester 1 AY2026/2027**

---

## Contents

- [How it works](#how-it-works)
- [Gallery](#gallery)
- [Hardware setup](#hardware-setup)
- [Repository layout](#repository-layout)
- [Building the bitstream in Vivado](#building-the-bitstream-in-vivado)
- [Programming the boards](#programming-the-boards)
- [Using Kryptonite](#using-kryptonite)
- [Simulation](#simulation)
- [Software: keys and the neural network](#software-keys-and-the-neural-network)
- [Recreating everything from scratch](#recreating-everything-from-scratch)
- [Security model](#security-model)
- [Results](#results)
- [Team](#team)
- [References](#references)

---

## How it works

```mermaid
flowchart LR
    subgraph B1["Sender board"]
        M["Mouse drawing<br/>(Bresenham strokes, 96x64 canvas)"] --> D["Crop + downsample<br/>to 8x8 greyscale"]
        D --> NN["TinyML classifier<br/>64-64-10, Q8.8"]
        K["PS/2 keyboard<br/>16-char editor"] --> P
        NN --> P["32-byte plaintext"]
        P --> E["K-PKE encryption<br/>parallel NTT multiplier"]
        E --> TX["12 x 128-byte packets<br/>checksum + stop-and-wait ARQ"]
    end
    subgraph B2["Receiver board"]
        RX["Packet receiver<br/>rebuilds 768 coefficients"] --> DEC["NTT decryption<br/>v - s^T u"]
        DEC --> FX["Plaintext reveal<br/>particle effects"]
    end
    TX -- "UART 115200 baud over Pmod JA" --> RX
    RX -. "ACK / NAK" .-> TX
```

**Encryption (sender).** The message is padded to 32 bytes and encrypted with the ML-KEM-512 K-PKE scheme (k = 2, n = 256, q = 3329). A 64-bit LFSR supplies the 1,280 noise coefficients each encryption needs. The six polynomial products are computed by two forward NTT cores running in parallel, a shared pipelined modular multiplier with Barrett reduction, and an inverse NTT.

**Link.** The 1,536-byte ciphertext (768 twelve-bit coefficients) goes out as twelve 128-byte packets. The UART uses a fractional baud generator, 16x oversampling with a majority vote, checksummed packets and stop-and-wait ARQ with ACK/NAK, a timeout and up to three retries. The packet format is described in [docs/ciphertext_uart.md](docs/ciphertext_uart.md).

**Decryption (receiver).** The receiver rebuilds the ciphertext, computes w = v - s<sup>T</sup>u using NTT butterflies, Kyber's pairwise basecase multiply and divider-free Barrett reduction, then thresholds each coefficient back into a bit. This takes about 33,800 cycles, compared with 656,128 for the schoolbook version.

**Digit recognition.** Mouse strokes are joined with Bresenham lines and painted with a 3x3 or 5x5 brush. The drawing is cropped to its bounding box, centred and downsampled to an 8x8 grid of values from 0 to 16. A 64-64-10 neural network with ReLU, trained on MNIST digits re-rendered to look like board drawings plus the scikit-learn digits set, classifies it with 97.2% test accuracy.

> **Note:** The keys committed here, including the receiver's secret key, are a **public demo key set** kept so that anyone can recreate and check the project. Don't use them to protect anything real. See [Security model](#security-model).

---

## Gallery

|                                                             |                                                           |                                                              |
| :---------------------------------------------------------: | :-------------------------------------------------------: | :----------------------------------------------------------: |
|       ![Splash screen](docs/images/splash_screen.jpg)       |      ![Drawing a digit](docs/images/draw_digit.jpg)       |    ![Classified digit](docs/images/digit_classified.jpg)     |
|                   Start-up splash screen                    |              Drawing a digit with the mouse               |            Classification result with OK / RETRY             |
|   ![Hex rain while encrypting](docs/images/hex_rain.jpg)    |  ![Sender ciphertext](docs/images/sender_ciphertext.jpg)  | ![Keyboard compose screen](docs/images/keyboard_compose.jpg) |
|                  Hex rain while encrypting                  |                 Ciphertext on the sender                  |                   Keyboard compose screen                    |
| ![Receiver ciphertext](docs/images/receiver_ciphertext.jpg) | ![Receiver plaintext](docs/images/receiver_plaintext.jpg) | ![7-segment link stats](docs/images/seven_segment_stats.jpg) |
|             Ciphertext arriving at the receiver             |             Decrypted message on the receiver             |                   7-segment link counters                    |

|                       Parallel NTT multiplier                        |                     Decryption noise margin                     |
| :------------------------------------------------------------------: | :-------------------------------------------------------------: |
|   ![NTT multiplier block diagram](docs/images/ntt_multiplier.png)    | ![Decryption noise histogram](docs/images/decryption_noise.png) |
|                   **NTT vs schoolbook decryption**                   |          **Classifier accuracy vs hidden-layer size**           |
| ![NTT vs schoolbook cycle counts](docs/images/ntt_vs_schoolbook.png) |       ![TinyML accuracy](docs/images/tinyml_accuracy.png)       |

---

## Hardware setup

For each board you need:

- a Digilent **Basys 3** (Artix-7 `xc7a35tcpg236-1`) and a micro-USB cable
- a **Pmod OLED RGB** (96x64) in port **JC**
- a **USB mouse** (sender drawing digits) or a **USB keyboard** (sender typing text) in the USB host port. A receiver doesn't need either.

### Connecting the two boards

The boards talk over a UART on Pmod **JA** (115200 baud, 8N1, 3.3 V logic). Each board transmits on JA1 and receives on JA2, so the two signal wires cross over. Use three female-to-female jumper wires:

| Wire | Board A pin           | Board B pin           | FPGA pin (both boards) |
| ---- | --------------------- | --------------------- | ---------------------- |
| 1    | **JA1** (TX, `JA[0]`) | **JA2** (RX, `JA[1]`) | J1 → L2                |
| 2    | **JA2** (RX, `JA[1]`) | **JA1** (TX, `JA[0]`) | L2 ← J1                |
| 3    | **JA5** (GND)         | **JA5** (GND)         | ground                 |

```
   Board A  Pmod JA (top row)                 Board B  Pmod JA (top row)
   ┌────┬────┬────┬────┬─────┬─────┐          ┌────┬────┬────┬────┬─────┬─────┐
   │ 1  │ 2  │ 3  │ 4  │  5  │  6  │          │ 1  │ 2  │ 3  │ 4  │  5  │  6  │
   │ TX │ RX │ nc │ nc │ GND │ VCC │          │ TX │ RX │ nc │ nc │ GND │ VCC │
   └─┬──┴─┬──┴────┴────┴──┬──┴─────┘          └─┬──┴─┬──┴────┴────┴──┬──┴─────┘
     │    │               │                     │    │               │
     │    └───────────────┼─────────────────────┘    │               │
     └────────────────────┼──────────────────────────┘               │
                          └──────────────────────────────────────────┘
```

- **Both signal wires are needed, even with one sender and one receiver.** The receiver sends an ACK or NAK back for every packet, and the sender resends anything that isn't acknowledged. With only one wire, every send ends in FAIL after three retries.
- **Don't connect VCC (JA6 or JA12).** Each board is powered by its own USB cable.
- **Share ground.** Wire JA5 to JA5 (JA11 is also ground) so both boards agree on logic levels.
- JA3, JA4 and the bottom row (JA7 to JA10) are unused. The RX pin has an internal pull-up, so an unplugged board reads the line as idle.
- Program both boards and pick their roles before sending.

To try the link on **one board**, either pick **SELF TEST** in the start-up menu or raise **sw4** (loopback). Both route TX back to RX inside the FPGA, so no wires are needed.

---

## Repository layout

```
kryptonite/
├── rtl/                        Synthesisable design (everything here goes into the build)
│   ├── top/                    My_Top_Module (board top), top_fsm (message layer)
│   ├── crypto/
│   │   ├── ntt/                NTT / inverse NTT cores, butterflies, Barrett, pipelined mod-mult
│   │   ├── encrypt/            K-PKE sender, noise sampler, shared poly multiplier, serializer
│   │   └── decrypt/            NTT decryption engine, basecase multiply, receive-and-decrypt
│   ├── link/                   UART tx/rx, baud generator, packets, ARQ link, ciphertext rx
│   ├── vision/                 stroke engine, canvas, downsampler, TinyML core
│   ├── ui/                     screens, toolbar, start-up menu, font, PS/2 keyboard, LEDs, 7-seg
│   ├── fx/                     particle, spring and effects engine
│   └── vendor/                 course-provided Oled_Display, MouseCtl, Ps2Interface
├── mem/                        .mem files read by synthesis (twiddles, secret key, ciphertext ROM, NN weights)
├── constraints/                kryptonite_basys3.xdc (pin map for My_Top_Module)
├── sim/
│   ├── tb/                     testbenches, grouped like rtl/ (crypto, link, vision, ui, fx, top)
│   ├── models/                 poly_mult_model.sv (fast behavioural multiplier for UI sims)
│   ├── vectors/                expected outputs used by the crypto testbenches
│   └── scripts/                run_crypto.ps1, synth_crypto.tcl, Python checkers
├── software/
│   ├── crypto/                 key generation, encryption and NTT reference models, demo keys, test vectors
│   └── ml_engine/              training, quantisation and .mem export for the classifier
├── extras/                     not part of the final build, kept for reference
│   ├── schoolbook_decryptor/   first decryption core, used to verify the NTT version
│   ├── standalone_vision_link/ one-board bring-up top for drawing + UART only
│   └── basys3_master_template.xdc
└── docs/                       ciphertext_uart.md and the images used here
```

---

## Building the bitstream in Vivado

The team built with **Vivado 2025.2** on Windows. Vivado does not run natively on macOS.

### 1. Create the project

1. Open Vivado and choose **File → Project → New**.
2. Name the project `kryptonite` and set its location to the `vivado/` folder inside this repository. `vivado/` is git-ignored, so build outputs never end up in commits.
3. Choose **RTL Project** and tick **Do not specify sources at this time**.
4. Pick the part **xc7a35tcpg236-1** (or the Basys 3 board, if you have Digilent's board files installed) and click **Finish**.

### 2. Add the design sources

1. In **Sources**, click **+ → Add or create design sources**.
2. **Add Directories →** select `rtl/`. This brings in every `.v` and `.vhd` file, including subfolders.
3. **Add Files →** select every file in `mem/` (11 files) and every file in `software/crypto/keys/board1/` (6 files: `A00`, `A01`, `A10`, `A11`, `t0`, `t1`). Set the file type filter to _All Files_ if the `.mem` files don't appear.
4. **Untick** _Copy sources into project_ so that Vivado works on the files in the repository. Click **Finish**.

Vivado finds `$readmemh` files by name when they are part of the project, which is how the encryptor finds the Board 1 keys even though `My_Top_Module` refers to them as `crypto/keys/board1/...`.

### 3. Add the constraints

**+ → Add or create constraints → Add Files →** `constraints/kryptonite_basys3.xdc`.

Don't add `extras/basys3_master_template.xdc`. It is the commented-out course template.

### 4. Set the top module and build

1. In the **Sources** hierarchy, right-click **My_Top_Module** and choose **Set as Top** if it isn't bold already.
   You may see `poly_mult_model` listed as missing. That's expected: it is a simulation-only model, used only when the `SIM_MULTIPLIER` parameter is 1 (the default is 0).
2. Click **Generate Bitstream** in the Flow Navigator. Vivado runs synthesis and implementation first. A full build takes several minutes.
3. The bitstream is written to `vivado/kryptonite.runs/impl_1/My_Top_Module.bit`.

If you retrain the classifier or change the keys, copy the new `.mem` files into `mem/` (or `software/crypto/keys/board1/`) and rebuild. Vivado reads them at synthesis time.

---

## Programming the boards

Both boards get the **same** bitstream. Each board's role is picked at run time from the start-up menu, so there's nothing to change between them.

This is how the team programmed the boards: over USB with Vivado's Hardware Manager, one board at a time. The design is held in the FPGA's volatile memory, so it's lost when a board is switched off and has to be programmed again after every power cycle.

1. Connect each board to the computer with its micro-USB cable (the PROG/UART port, J4) and turn it on with the power switch. Both boards can stay plugged in at the same time.
2. In Vivado, open **Hardware Manager → Open Target → Auto Connect**. With two boards connected, the Hardware window lists two targets (`localhost › Digilent/<serial number>`), each with its own `xc7a35t_0` device.
3. Right-click the first board's `xc7a35t_0`, choose **Program Device**, select `vivado/kryptonite.runs/impl_1/My_Top_Module.bit` and click **Program**. The board's DONE LED lights up and the OLED shows the splash screen.
4. Right-click the second board's `xc7a35t_0` and program it with the same `.bit` file.

Programming over USB works whatever position the **JP1** programming-mode jumper is in (its three positions are marked QSPI, JTAG and USB on the board). JP1 only decides what the board loads by itself at power-on: from its onboard flash (QSPI), from a USB stick (USB), or nothing until a computer programs it (JTAG). Boards set to QSPI usually show Digilent's factory self-test until you program them, which is harmless.

---

## Using Kryptonite

### Start-up

Raise **sw15** (reset) and lower it again. The board shows the **KRYPTONITE** splash screen.

1. **btnR** opens **SELECT MODE**. Use **btnU / btnD** to move and **btnC** to pick.
2. **SENDER**: draw or type messages and send them.
3. **RECEIVER** then offers:
   - **LISTEN**: wait for ciphertext from the other board.
   - **SELF TEST**: one board. Encrypt your own message, loop it back and decrypt it.
4. Hold **btnL** for one second, or reset, to return to the splash screen.

**sw13** selects the input device: down for the **mouse** board, up for the **keyboard** board. Reset after changing it.

### Sending (mouse board)

1. Draw a digit on the canvas. Toolbar buttons along the bottom of the screen are clicked with the mouse; a click that starts on the toolbar never paints.
2. Click **CHECK**. The TinyML network classifies the drawing.
3. Click **OK** to add the digit to the message, or **RETRY** to redraw.
4. Open the message screen (**MSG**) and click **SEND**. The board encrypts the message (hex rain on screen), sends the twelve packets and shows **OK** once every packet is acknowledged, or **FAIL** after the retries run out. After a FAIL, **btnL** resends the same ciphertext.
5. After sending, the message rows show the real ciphertext. **btnR** shows the original digits again.

### Sending (keyboard board)

Type up to 16 letters, digits or spaces. **Enter** sends, **Esc** clears, **Backspace** deletes, and **Tab** cycles through compose, received text and received hex.

### Receiving

A new message first appears as ciphertext. **btnC** decrypts it (the ciphertext breaks into particles that form the plaintext, followed by fireworks). **btnR** flips between ciphertext and plaintext, **btnU** replays the reveal and **btnD** clears. On the keyboard board, Enter decrypts.

### Switches

Switches are read continuously, except **sw13**, which only takes effect after a reset.

| Switch          | Down (0)                                                       | Up (1)                                                                                                                                                                                                          |
| --------------- | -------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **sw15**        | Run                                                            | **Reset** (hold up, then lower to restart at the splash screen)                                                                                                                                                 |
| **sw14**        | Normal                                                         | **Debug: fake prediction.** CHECK skips the neural network and "recognises" the digit set on sw11 to sw8                                                                                                        |
| **sw13**        | **Mouse board** (draw digits)                                  | **Keyboard board** (type text). Reset after changing it                                                                                                                                                         |
| **sw12**        | Normal                                                         | **Debug cursor** (mouse board): btnU / btnD / btnL / btnR move a cursor and btnC acts as the left mouse button, so you can use the screens without a mouse. The button shortcuts below are off while this is up |
| **sw11 to sw8** |                                                                | Digit (binary, sw11 = MSB) used by the sw14 fake prediction                                                                                                                                                     |
| **sw7**         | unused                                                         | unused                                                                                                                                                                                                          |
| **sw6**         | Normal                                                         | **Ciphertext test:** SEND transmits the fixed test ciphertext (twelve 128-byte packets) instead of encrypting; the receiving board rebuilds it and checks every byte. LEDs show the progress (see below)        |
| **sw5**         | Reveal: ciphertext bursts into particles that form the message | Reveal: scramble-then-lock                                                                                                                                                                                      |
| **sw4**         | Normal (use the JA cable)                                      | **Loopback:** this board's TX feeds its own RX                                                                                                                                                                  |
| **sw3**         | Effects on                                                     | **Effects off** (plain screens: no slide-in, hex rain, reveal or fireworks)                                                                                                                                     |
| **sw2**         | Received message shown as **hex** (mouse board)                | Received message shown as **text** (mouse board)                                                                                                                                                                |
| **sw1**         | unused                                                         | unused                                                                                                                                                                                                          |
| **sw0**         | **5x5** brush                                                  | **3x3** brush                                                                                                                                                                                                   |

### Buttons

**Start-up menu**

| Button      | Splash screen    | SELECT MODE / receiver options            |
| ----------- | ---------------- | ----------------------------------------- |
| btnR        | Open SELECT MODE | Pick the highlighted option               |
| btnU / btnD |                  | Move the highlight                        |
| btnC        |                  | Pick the highlighted option               |
| btnL        |                  | Back from receiver options to SELECT MODE |

After the menu, **holding btnL for one second** returns to the splash screen from anywhere (unless sw12 is up).

**Mouse board** (the buttons mirror the on-screen toolbar)

| Button   | DRAW screen                   | RESULT screen                    | MSG screen                                                                   | RX screen (receiver / self test)                                       |
| -------- | ----------------------------- | -------------------------------- | ---------------------------------------------------------------------------- | ---------------------------------------------------------------------- |
| **btnU** | CHECK: classify the drawing   |                                  | Corrupt the next packet (demonstrates automatic resending)                   | Replay the reveal animation                                            |
| **btnC** |                               | OK: add the digit to the message | SEND: encrypt and send                                                       | Decrypt the ciphertext                                                 |
| **btnL** |                               | RETRY: discard and redraw        | After FAIL: resend the same ciphertext                                       |                                                                        |
| **btnD** | CLR: clear the canvas         | Discard and redraw               | CLR: clear the message                                                       | Clear the received message                                             |
| **btnR** | MSG: go to the message screen |                                  | Back to DRAW (or to RX in self test); after a send, show the plaintext again | Listen: flip between ciphertext and plaintext. Self test: back to DRAW |

A message holds up to 16 digits. While waiting for a result (WAIT screen), btnL or btnD cancels.

**Mouse:** left button paints, right button erases, middle button clears the canvas. A click that starts on the toolbar (bottom 10 rows) presses that button and never paints.

**Keyboard board:** type up to 16 letters, digits or spaces. **Enter** sends (after a send, Enter shows the plaintext again; on the RX screen, Enter decrypts), **Esc** clears, **Backspace** deletes, **Tab** cycles compose → received text → received hex. On the board, **btnU** on the compose screen corrupts the next packet, **btnL** resends after FAIL and **btnD** clears the received message.

### Displays

**7-segment:** cycles through the link counters every two seconds: **S** packets sent, **r** received, **E** receive errors (bad checksums, byte timeouts, bad lengths), **n** resends.

**LEDs:** while a message is being sent or decrypted, the LEDs sweep in a three-LED cascade whose direction shows the board's role. Otherwise they show:

| LEDs         | Normal mode                                              | Ciphertext test mode (sw6 up)                                           |
| ------------ | -------------------------------------------------------- | ----------------------------------------------------------------------- |
| LD15 to LD11 | Message length                                           | LD15 to LD4: one LED per ciphertext packet received (12 packets)        |
| LD10         | A note is shown (EMPTY canvas or ERR timeout)            |                                                                         |
| LD9          | Left mouse button held                                   |                                                                         |
| LD8 to LD5   | Last recognised digit (binary)                           |                                                                         |
| LD4          | Busy (classifying or sending)                            |                                                                         |
| LD3          | Canvas has ink                                           | Sending the test ciphertext                                             |
| LD2 to LD0   | UI screen number (0 DRAW, 1 WAIT, 2 RESULT, 3 MSG, 4 RX) | LD2: all packets sent, LD1: check PASS, LD0: check FAIL or send gave up |

---

## Simulation

### In the Vivado GUI

1. **+ → Add or create simulation sources**: add the `sim/tb/` and `sim/models/` directories, plus every file in `sim/vectors/` and `mem/`.
2. Right-click a testbench (for example `tb_ntt` or `tb_uart`) under **Simulation Sources** and choose **Set as Top**.
3. **Run Simulation → Run Behavioral Simulation**, then run to the end. Each testbench prints `PASS` or a description of what failed.

Testbenches that encrypt (`tb_encrypt`, `tb_board1_send`, `tb_board1_top`, `tb_ciphertext_*`) expect the key and test-vector folders under `crypto/...` relative to the simulation run folder. Use the script below for those.

### Crypto regression script (Windows PowerShell)

```powershell
./sim/scripts/run_crypto.ps1 -VivadoBin 'C:/AMD/2025.2/Vivado/bin'
```

This stages the keys and vectors into `.crypto.sim/` (git-ignored), runs the six crypto and Board 1 regressions in the Vivado simulator, and checks the captured ciphertext against the Python reference, decrypting it with the Board 2 key in `software/crypto/keys/board2/`.

For a quick synthesis, timing and utilisation estimate without the GUI:

```powershell
& 'C:/AMD/2025.2/Vivado/bin/vivado.bat' -mode batch -source sim/scripts/synth_crypto.tcl -tclargs My_Top_Module
```

Leave out `-tclargs My_Top_Module` to synthesise only the polynomial multiplier.

### Quick tests with Icarus Verilog

Run these from the repository root:

```bash
# UART link: two boards, broken wire, retries
iverilog -g2005 -o sim_uart sim/tb/link/tb_uart.v rtl/link/{uart_link,baud_gen,uart_tx,uart_rx,sync_fifo,pkt_tx,pkt_rx}.v
vvp sim_uart

# NTT layers against the Python reference (needs the .mem files in the run folder)
mkdir -p run && cp mem/*.mem sim/vectors/*.mem run/ && cd run
iverilog -g2005 -o tb_ntt ../sim/tb/crypto/tb_ntt.v ../rtl/crypto/ntt/*.v && vvp tb_ntt
```

The drawing pipeline is checked against its Python twin (`software/ml_engine/preprocess.py`). Run this from `sim/scripts/vision/`; it needs `numpy`:

```bash
python3 gen_vision.py      # 26 random and hand-made stroke tests -> stim_vision.txt, expected_vision.json
iverilog -g2005 -o sim_vision ../../tb/vision/tb_vision.v ../../../rtl/vision/{vision_top,stroke_engine,canvas_mem,downsampler}.v
vvp sim_vision             # writes out_vision.txt
python3 check_vision.py    # compares canvas and 8x8 grid for every test, prints ALL PASS
```

Use `-g2005` for the `.v` files. One of them uses `within` as a signal name, which is a reserved word in SystemVerilog mode. `-g2012` works for the `.sv` testbenches that don't pull in the UI files.

---

## Software: keys and the neural network

### Crypto (`software/crypto/`)

All four scripts use only the Python standard library.

| Script        | What it does                                                                                                                                                                                                                                                                                    |
| ------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `keygen.py`   | Generates a K-PKE key set: `keys/board1/` (public matrix A and t) and `keys/board2/` (secret s). Refuses to run if `keys/` already exists.                                                                                                                                                      |
| `encrypt.py`  | Checks the key set (fixed vector plus 1,000 random round trips) and exports the fixed test vector to `test_vectors/`: the noise used by the `FIXED_NOISE` mode and the ciphertext of _"Kryptonite FPGA encryption demo!"_.                                                                      |
| `ntt_ref.py`  | NTT reference model (FIPS 203, Algorithms 9 to 12). From the Board 2 key and the test ciphertext it writes the twiddle factors, the secret key in NTT form, the ciphertext ROM and every expected value the decryption testbenches check. `--repo` puts each file where the repository uses it. |
| `kpke_ref.py` | Independent schoolbook K-PKE model used as a cross-check. `--keys software/crypto/keys` runs it on the repo's key set; outputs go to the ignored `kpke_out/` folder.                                                                                                                            |

```bash
cd software
python -m crypto.encrypt               # verify keys, export test_vectors/
cd ..
python software/crypto/ntt_ref.py --repo   # regenerate mem/, sim/vectors/, extras/ decryption files
```

Running these on the committed keys reproduces every committed file exactly.

### Classifier (`software/ml_engine/`)

See [software/ml_engine/README.md](software/ml_engine/README.md) for the full pipeline. In short:

```bash
cd software/ml_engine
pip install -r requirements.txt
python prepare_mnist.py && python train.py && python export_weights.py && python verify_hw.py
```

Then copy `mem_files/hw.mem`, `hb.mem`, `ow.mem` and `ob.mem` into the top-level `mem/` folder and rebuild. A 32-neuron backup model is kept in `mem_files_h32/`.

---

## Recreating everything from scratch

Every generated file in the repository can be rebuilt from the scripts here. The committed outputs are already in place, so you only need this to change something (new keys, a retrained network) or to check the work.

**Requirements:** Python 3.10 or later, Vivado 2025.2 (or a nearby version) for the bitstream, and optionally Icarus Verilog for quick simulations. The classifier scripts also need the packages in `software/ml_engine/requirements.txt`; the crypto scripts need nothing beyond Python.

### Where each generated file comes from

| Files                                                                 | Generated by                                                             |
| --------------------------------------------------------------------- | ------------------------------------------------------------------------ |
| `software/crypto/keys/board1/*`, `keys/board2/*`                      | `keygen.py`                                                              |
| `software/crypto/test_vectors/*`                                      | `encrypt.py`                                                             |
| `mem/zetas`, `gammas`, `s0_hat`, `s1_hat`, `u0`, `u1`, `v`            | `ntt_ref.py --repo`                                                      |
| `sim/vectors/*`, `extras/schoolbook_decryptor/s0`, `s1`, `w_expected` | `ntt_ref.py --repo`                                                      |
| `mem/hw`, `hb`, `ow`, `ob`                                            | `software/ml_engine/` (train, then `export_weights.py`)                  |
| `software/ml_engine/mem_files/tb_*.mem`                               | `verify_hw.py`                                                           |
| `sim/scripts/vision/stim_vision.txt`, `expected_vision.json`          | `gen_vision.py`                                                          |
| `vivado/kryptonite.runs/impl_1/My_Top_Module.bit`                     | Vivado (see [Building the bitstream](#building-the-bitstream-in-vivado)) |

### Full rebuild

```bash
# 1. (Optional) new key set. keygen.py refuses to overwrite, so move the old one aside first.
#    For a key you want to keep secret, follow "Using a private key" under Security model instead.
mv software/crypto/keys software/crypto/keys_old
cd software && python -m crypto.keygen

# 2. Check the keys and export the fixed test vector
python -m crypto.encrypt
cd ..

# 3. Decryption ROMs, ciphertext ROM and testbench vectors
python software/crypto/ntt_ref.py --repo

# 4. (Optional) retrain the classifier, then copy its weights into mem/
cd software/ml_engine
pip install -r requirements.txt
python prepare_mnist.py && python train.py && python export_weights.py && python verify_hw.py
cp mem_files/hw.mem mem_files/hb.mem mem_files/ow.mem mem_files/ob.mem ../../mem/
cd ../..
```

5. Check the hardware against the new files with the [simulations](#simulation) (Icarus quick tests, `run_crypto.ps1`, the vision check).
6. [Build the bitstream](#building-the-bitstream-in-vivado) and [program both boards](#programming-the-boards).

With a new key set, the two boards still share one bitstream: the sender's public key and the receiver's secret key are both built in.

---

## Security model

Kryptonite follows **Kerckhoffs's principle**: the whole design is public (RTL, scripts, parameters, test vectors), and its security is meant to rest only on the secret key. In other words, publishing this repository doesn't weaken the scheme. Publishing a secret key does.

### The committed keys are public demo keys

| Files                                          | What they are                                          |
| ---------------------------------------------- | ------------------------------------------------------ |
| `software/crypto/keys/board1/A*.mem`, `t*.mem` | Public key (safe to publish)                           |
| `software/crypto/keys/board2/s0.mem`, `s1.mem` | **Secret key**                                         |
| `mem/s0_hat.mem`, `mem/s1_hat.mem`             | The same secret key in NTT form, read by the decryptor |
| `extras/schoolbook_decryptor/s0.mem`, `s1.mem` | Copies of the secret key for the reference decryptor   |

The secret key has been in this repository's history since November 2026. It's committed on purpose, the same way NIST publishes secret keys alongside its known-answer test vectors: anyone can rebuild the project and check every result bit for bit. Treat it as a test key. It protects nothing.

### Limitations of this design

Kryptonite was built as the final project for EE2026 to demonstrate the ML-KEM-512 encryption core on an FPGA. It isn't a secure product:

- **The secret key is built into the bitstream.** It sits in block-RAM ROM, so anyone with the `.bit` file or a programmed board can read it out. Keys are also generated offline on a computer, not on the device.
- **The encryption noise isn't cryptographically random.** It comes from a 64-bit LFSR, which is predictable. ML-KEM samples noise with SHAKE from a true random seed.
- **It implements K-PKE, not the full ML-KEM.** K-PKE is only secure against passive attackers. FIPS 203 wraps it in a Fujisaki-Okamoto transform to make ML-KEM secure against chosen-ciphertext attacks, and doesn't approve K-PKE on its own.
- **The public matrix A is stored directly** rather than expanded from a 32-byte seed as FIPS 203 specifies.
- **The link isn't authenticated.** The packet checksum catches transmission errors, but anyone with access to the wire could inject packets.

A real deployment would generate the key pair on the receiving board from a true random source, keep the secret key on that board, send only the public key to senders, and implement the full ML-KEM.

### Using a private key

No code changes are needed: the [full rebuild](#full-rebuild) steps create a new key set and every file derived from it. To keep that key private:

1. Work in a separate copy of the repository that you never push, or on a local branch that is never pushed.
2. Move the demo keys aside and generate new ones, then run steps 2 and 3 of the full rebuild (`encrypt.py`, then `ntt_ref.py --repo`).
3. Check the hardware with the [simulations](#simulation) and build the bitstream as usual.
4. **Don't commit the result.** `git status` will show the new secret key in `software/crypto/keys/board2/`, `mem/s0_hat.mem`, `mem/s1_hat.mem` and `extras/schoolbook_decryptor/`. To go back to the demo key set, run `git restore software/crypto mem sim/vectors extras` and delete the moved-aside folder.

Keep the resulting `.bit` file private too, since it contains the secret key.

---

## Results

|                                              |                                                                                   |
| -------------------------------------------- | --------------------------------------------------------------------------------- |
| Polynomial multiplier (standalone synthesis) | +1.805 ns setup slack at 100 MHz, 10/10 reference products                        |
| Encryption                                   | 5/5 simulated UART captures match the Python reference                            |
| Decryption                                   | 33,800 cycles with NTT vs 656,128 schoolbook (19x fewer); bit-exact per NTT layer |
| Decryption noise                             | worst case 141 against a decision margin of 832, so every bit decodes correctly   |
| Classifier                                   | 97.2% (5x5 brush) and 96.7% (3x3 brush) on MNIST test digits rendered board-style |
| UART                                         | 0.003% baud error, 16x oversampling, ACK/NAK with timeout and 3 retries           |

---

## Team

| Member                      | Components                                                                                                                                                                                                         |
| --------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **Balakrishnan Shrikkanth** | FPGA lattice encryption (K-PKE sender, LFSR noise, parallel NTT multiplier), offline key generator and reference model, reliable ciphertext send, TinyML integration                                               |
| **Garg Divyansh**           | NTT-accelerated post-quantum decryption engine (NTT / inverse NTT, basecase multiply, Barrett reduction), K-PKE and NTT Python reference models, neural network training, quantisation and the TinyML MAC datapath |
| **Madnani Khushi**          | Reliable UART link (baud generator, oversampling, packets, ARQ), ciphertext receiver, mouse drawing pipeline and downsampling, effects physics, splash screen and start-up menu                                    |
| **Madhu Kumar Anannya**     | User interface (mouse toolbar, per-pixel renderer, font ROM and text renderer), PS/2 keyboard reader and editor, message layer, LED cascade, board-role handling                                                   |

---

## References

- Digilent, [Basys 3 Reference Manual](https://digilent.com/reference/programmable-logic/basys-3/reference-manual)
- NIST, [FIPS 203: Module-Lattice-Based Key-Encapsulation Mechanism Standard](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.203.pdf), §§5.1–5.2, Aug. 2024
- P. Alfke, _Efficient Shift Registers, LFSR Counters, and Long Pseudo-Random Sequence Generators_, Xilinx XAPP052, 1996 (64-bit LFSR taps)
- EE2026 project template: `Oled_Display.v`, `Mouse_Control.vhd`, `Ps2Interface.vhd`
- [Bresenham's line algorithm](https://en.wikipedia.org/wiki/Bresenham%27s_line_algorithm), [UART](https://en.wikipedia.org/wiki/Universal_asynchronous_receiver-transmitter), [Stop-and-wait ARQ](https://en.wikipedia.org/wiki/Stop-and-wait_ARQ), [Linear-feedback shift register](https://en.wikipedia.org/wiki/Linear-feedback_shift_register), [Damping](https://en.wikipedia.org/wiki/Damping)
