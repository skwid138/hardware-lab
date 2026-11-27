# Hardware Lab

Hardware Lab is a small workspace for learning from multiple devices, keeping
evidence-backed investigation notes, and building narrowly scoped reusable
tools. Each investigation separates what a user observed from what sources
support, what remains a hypothesis, and what is still unknown.

This repository does not treat USB identification as proof of device identity
or protocol safety. Hardware experiments require their own review and explicit
authorization. See [AGENTS.md](AGENTS.md) before handling a device or publishing
results.

## Repository layout

- `investigations/`: reviewed summaries for individual devices.
- `tools/`: small utilities with constrained, documented behavior.
- `tests/`: offline tests. They do not require hardware or HIDAPI.
- `.project-plans/`: ignored planning and local research notes.
- `.local/`: ignored private captures and raw or proprietary artifacts.

## Current investigations and equipment

The first investigation is the [Treedix TRX5-0816](investigations/treedix-trx5-0816/README.md).
The equipment notes there describe user-reported observations, not independent
measurements or a recommendation to connect an adapter to the tester.

Available tools include a DSD TECH SH-U09C5 FT232R UART adapter, configured at
3.3 V for a verified loopback test, and two CH341A programmer boards. Their
voltage-conversion claims have not been independently measured. There is no
multimeter or standalone logic analyzer in the current equipment set. UART
levels and pad functions on the Treedix remain unverified, so the UART adapter
has not been connected to it.

Potential future investigations include a Heltec T114 running MeshCore, two
Seeed SenseCAP T1000-E devices, and a Raddy RF919. They have not been examined
in this repository yet.

## Quick start

Run the offline tests with the Python standard library:

```sh
python3 -B -m unittest discover -s tests -v
```

The STC USB helper only enumerates HID metadata for VID:PID `34bf:1001`. It does
not open the interface or exchange reports. If you deliberately choose to run
it while the target is in its USB-ISP state, use Python 3.14 and the pinned
inline dependency:

```sh
uv run --python 3.14 tools/stc_usb_enumerate.py
```

The first `uv` run may need network access to resolve `hidapi==0.15.0`. HID
enumeration can still cause operating-system descriptor activity; it is not a
claim of electrical passivity. The output includes device paths and may include
other identifying metadata. The helper prints only to stdout and does not save
captures. If you choose to redirect output, use a file under `.local/`, review
it, and remove private or proprietary values before sharing any excerpt.

## License

The MIT license in [LICENSE](LICENSE) applies only to original contributions in
this repository. It does not relicense third-party code, documentation,
firmware, binaries, trademarks, or hardware. Preserve each third-party
copyright and license notice, and obtain permission before redistributing
material whose rights are unclear.
