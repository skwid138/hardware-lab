# Treedix TRX5-0816 cable tester

This investigation records evidence about one user-owned tester. The exact PCB
revision and MCU are not confirmed. The detailed, ignored source review is in
`.project-plans/research/treedix-stc-usb-isp.md` in the working checkout; it is
not part of the public research record.

## Evidence status

### User-observed, not independently reproduced

- The tester has a 2.4-inch display and operates from USB power without a
  battery. Its enclosure has a single-AAA compartment and a Battery/Vin-C
  selector, with `DC 5-12V` marked on the case.
- Pads marked `V`, `R`, `T`, and `G` are accessible. Their likely voltage, RX,
  TX, and ground functions are unverified. Battery charging behavior is
  unknown.
- An unidentified rechargeable lithium cell did not power the tester. It was
  removed. **Do not recharge or reuse it.** The tester still operates from
  ordinary USB power.
- Normal USB power does not expose a USB peripheral in the mode the user
  observed. The user reported entering an STC USB-ISP state by disconnecting
  USB, selecting Vin-C, holding the function button while reconnecting a
  data-capable USB-C cable, then releasing the button after a few seconds. In
  that state the user observed a full-speed HID interface with VID:PID
  `34bf:1001`, product string `USB-ISP`, manufacturer string `STC`, and no
  serial number. This was enumeration only; no interface was opened and no
  reports were exchanged.

### Photo-observed, from the supplied component-side image

![User-supplied PCB component side, rotated 180 degrees and lightly cropped at the sides; embedded metadata removed.](images/pcb-component-side.png)

- The derivative is rotated 180 degrees and cropped 200 pixels from the left
  and 232 pixels from the right of the rotated image; the full image height is
  retained. It was converted to sRGB before embedded metadata was stripped.
  There are no annotations, retouching, or synthesized image content. Embedded
  EXIF, XMP, GPS, and Apple metadata were removed; the original photo was left
  unchanged.
- The board silkscreen has readable groups `5.2` and `4.10`. The short
  separator appears to be an underscore, so it is transcribed as `5.2_4.10`.
  This photo reading is not a confirmed PCB revision or firmware version.
- The central U1 package has no readable marking in this photo. This does not
  establish that a marking was removed. **Correction:** an earlier visual
  estimate of about 80 leads was incorrect. The photo shows 16 visible leads on
  each of the four sides, 64 total. This is a photo-observed quad-flat lead
  count, not a verified package specification or MCU identity.
- The component markings appear to show L1 `100` and L2 `2R2`. Two nearby areas
  look consistent with switching-converter layouts, but their functions are
  unverified and this does not establish battery-charging capability. U2 and U3
  appear to be small eight-pin packages, but their functions are unknown. This
  photo does not establish whether either is a memory device or whether the
  board contains external flash.
- In this rotated image, the four test-pad labels read left to right `V`, `R`,
  `T`, `G`. These are silkscreen labels only; they do not prove voltage,
  ground, signal direction, or pad function.

### Equipment and limits

- The DSD TECH SH-U09C5 FT232R UART adapter has logic-level choices from 1.8 V
  to 5 V and was set to 3.3 V. The user verified its controls with 115200-baud
  loopback: a jumper between adapter RX and TX produced positive echo, and
  removing it produced no echo. `pyserial` reported `Match True`.
- The UART adapter has **not** been connected to the tester. The pad functions
  and electrical levels are unknown. Loopback validates the adapter path, not
  the tester's UART.
- The user has a CH341A 1.7 programmer advertised with integrated 1.8/2.5/3.3/5
  V conversion. That claim has not been measured. An older AiTrip CH341A may
  expose logic levels tied to VCC and could be unsafe for an unknown target.
- No multimeter or standalone logic analyzer is available. The project has no
  verified basis for connecting to the board's pads.
- Future candidates are a Heltec T114 running MeshCore, two Seeed SenseCAP
  T1000-E devices, and a Raddy RF919. They are not part of this investigation.

Public examples must use placeholders such as
`/dev/cu.usbserial-EXAMPLE`. The user's actual serial-device path belongs only
in ignored local notes.

## Findings and limits

- **Source-verified:** The [HIDAPI 0.15.0 Python binding](https://raw.githubusercontent.com/trezor/cython-hidapi/0.15.0/hid.pyx)
  enumerates interface metadata, not MCU identity or accepted commands. HID
  report structure is defined by the report descriptor ([USB HID 1.11,
  §§6.2 and 7.2](https://www.usb.org/sites/default/files/hid1_11.pdf)).
- **Source-verified:** The reviewed STC USB tools do not establish a safe,
  non-destructive identity request for this tester. The [pinned `robinkrens`
  gist](https://gist.githubusercontent.com/robinkrens/47a98e58087623059d809175a30b0f42/raw/27a4ff6029feb4d146e7aef8ed4311735799fead)
  opens the interface and sends operations labelled `unlock` and `erase`; its
  tested-only-on-STC32F12K54 note and labels do not establish those operations'
  semantics for this board. The [pinned `stc8usb.py`](https://raw.githubusercontent.com/wagiminator/MCU-Flash-Tools/52a9a1427fccc4177910f59b4b79514a79462d29/stc8usb.py)
  lists STC8H8KxxU parts, and its information path opens the interface and
  exchanges initialization and baud-setting messages. That is not evidence of
  STC32 or Treedix support. Neither source has been run.
- **Reported:** A third-party teardown describes multiple TRX5-0816 hardware
  generations and identifies an STC32G12K128 in a later, unmarked board. It does
  not establish that the user's board is that revision ([2026-07-18 teardown](https://tomoca2.hatenablog.com/entry/2026/07/18/082657)).
- **Hypothesis:** STC32G12K128 remains plausible based on the [reported
  identification on a later board](https://tomoca2.hatenablog.com/entry/2026/07/18/082657)
  and the visual similarity noted below. The user's MCU is not confirmed, and
  this does not establish firmware compatibility.
- **Unknown:** The exact board revision, pad functions and voltages, battery
  charging circuit behavior, firmware version, read-only USB identity support,
  and revision-matched recovery firmware. The [official Treedix support page](https://treedix.com/pages/support),
  [Firmware Center](https://treedix.com/pages/firmware), and [March 2026 update report](https://shkspr.mobi/blog/2026/03/firmware-update-for-the-treedix-trx5-0816-cable-tester/)
  do not establish a recovery path for this exact revision.

### Visual comparison with the teardown photos

The [July 2026 teardown](https://tomoca2.hatenablog.com/entry/2026/07/18/082657)
contains photos of three different TRX5-0816 board generations. Those reference
photos remain under ignored `.local/` paths; they are not included here because
their redistribution license is unclear.

- The user's photo shares the broad connector and switch arrangement seen in
  the teardown images. Its visible L1 `100` and L2 `2R2` markings look closest
  to the article's Gen3 photo. This is visual similarity, not proof that the
  user's board is Gen3 or the same revision.
- The user's photo and the Gen3 reference both show the groups `5.2` and
  `4.10` with a similarly short separator. The user's separator is read as an
  underscore in this document. This visual match does not establish a Gen3
  identification, PCB revision, or firmware version.
- The article reports an STC8H8K64U and populated 4 MB external flash on Gen1,
  and a marked STC32G12K128 with the external-flash position unpopulated on
  Gen2. The user's U1 is unreadable, and U2/U3 cannot be identified from this
  photo, so neither the MCU nor external-flash population can be matched from
  that comparison.
- The article reports STC32G12K128 on its later, unmarked Gen3 board. The
  manufacturer lists the STC32G12K128 in an LQFP64 package ([product page](https://stcmicro.com/stc/stc32g12k128.html),
  [features PDF](https://stcmicro.com/datasheet/STC32G12K128_Features.pdf)).
  The photo-observed 64-lead count is compatible with that package listing, but
  does not identify U1 as an STC32G12K128 or verify package pitch or thickness.

Do not treat USB enumeration as protocol identification. USB's control-transfer
maximum packet size is not a HID report length ([USB 2.0, §5.5.3](https://www.usb.org/document-library/usb-20-specification));
report fields, sizes, and IDs come from the HID report descriptor ([USB HID
1.11, §§6.2 and 7.2](https://www.usb.org/sites/default/files/hid1_11.pdf)).
Bootloader initialization is not proven harmless for this board: the cited
programmer sources open the interface and exchange messages, and the gist also
labels later operations `unlock` and `erase`. Those source behaviors are not
measurements of this unit, and a label such as “info” or “unlock” does not
establish safety.

## Next step

The available photo supports a layout comparison only. The exact board revision,
MCU, firmware version, pad functions and voltages, battery charging behavior,
and recovery path remain unknown. No additional device handling is proposed.

After the revision is established, the user may decide whether to contact
Treedix to ask for a firmware package and recovery procedure matched to that
revision, and whether an explicitly read-only identity operation is supported.
No inquiry has been sent. Do not attempt HID reports, firmware updates, UART
connections, or recovery operations until the exact operation, side effects,
and recovery path are documented and separately reviewed.
