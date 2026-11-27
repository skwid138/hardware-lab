# Hardware Lab contributor and agent rules

These rules apply to every device and tool in this repository. Read the device
investigation and cited sources before proposing any physical or protocol work.

## Hardware safety and scope

- Treat device identity, board revision, pad labels, voltage levels, battery
  chemistry, and firmware compatibility as unknown until evidence establishes
  them for the exact unit.
- Never recharge or reuse an unidentified battery. Do not connect a programmer,
  UART adapter, or test lead to an unverified pad or voltage domain.
- Do not open a device, attach probes, enter a bootloader, send or receive HID
  reports, issue MCU commands, read or write firmware, unlock protection, erase,
  or alter hardware unless a separate task explicitly authorizes that exact
  operation after safety review.
- The STC USB helper is an enumeration-only exception. It may call
  `hid.enumerate(0x34bf, 0x1001)` only. It must not import HIDAPI at module
  import time, construct or open a device, read or write, request a report
  descriptor, use feature reports, or send commands. Do not run it during setup,
  tests, or review. A user must choose when to invoke it.
- Enumeration can trigger operating-system descriptor activity. Do not describe
  it as electrically passive or as a protocol exchange proven safe for a board.
- Third-party hardware-facing code may be inspected as text only. Never import
  or execute it as part of research or tests.

## Evidence and reporting

- Label claims as **user-observed**, **source-verified**, **reported**,
  **hypothesis**, or **unknown**. A third-party report is not direct evidence
  about the user's unit.
- Cite source URLs and pin repository sources to a commit or release. State what
  the source does and does not establish.
- USB VID/PID, product strings, and interface class identify an enumerated USB
  interface, not the MCU, firmware revision, or a supported command protocol.
- A USB endpoint's maximum packet size is not a HID report length. HID report
  sizes and report IDs require the report descriptor; this project does not
  retrieve it.
- If a safe, revision-matched identity operation or recovery path is not
  established, recommend offline evidence gathering instead. Never infer that
  an operation is read-only from its name or from another board revision.

## Private data, publication, and licensing

- Keep raw captures, machine-specific paths, serial numbers, photos not cleared
  for sharing, and proprietary or unlicensed files under `.local/` or another
  ignored local location. `.local/` is excluded by `.gitignore`.
- Review and sanitize every example before publication. Use placeholders such
  as `/dev/cu.usbserial-EXAMPLE`, never a workstation-specific device path.
- Do not copy third-party source or firmware into the repository unless its
  license and redistribution rights permit it. The root MIT license covers
  original project contributions only; it does not change third-party rights.
- Do not publish, upload, or contact a manufacturer on the user's behalf unless
  separately requested and authorized.
