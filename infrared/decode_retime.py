#!/usr/bin/env python3


SYMBOL_MIN = 200
SYMBOL_MAX = 700
SYMBOL_THRESHOLD = 450
SYMBOL_THRESHOLD_CLEARANCE = 50
SYMBOL_SHORT = 315
SYMBOL_LONG = 2 * SYMBOL_SHORT

FLIPPER_IR_HEADER = '''Filetype: IR signals file
Version: 1
#
# Magyar Telekom IPTV set-top boxes
# Cisco ISB2001, Technicolor ISB2201, Tatung STB-3110, etc
#
'''


def main():
    codes_raw = {}
    with open('captures/codes_raw_measured.txt') as crf:
        for l in crf.read().strip().splitlines():
            l = l.strip()
            k = l.find(' ')
            button = l[:k]
            values = [int(x) for x in l[k:].replace(' ', '').split(',')]
            codes_raw[button] = values

    codes_bits = {}
    codes_retimed = {}

    for button, values in codes_raw.items():
        assert values[0] > 0 and values[-1] > 0

        line_bits = []
        values_retimed = []
        for x in values:
            assert (
                SYMBOL_MIN < abs(x) < SYMBOL_THRESHOLD - SYMBOL_THRESHOLD_CLEARANCE
                or SYMBOL_THRESHOLD + SYMBOL_THRESHOLD_CLEARANCE < abs(x) < SYMBOL_MAX
            )
            b = int(x > 0)
            if abs(x) < SYMBOL_THRESHOLD:
                values_retimed.append(SYMBOL_SHORT)
                line_bits.append(b)
            else:
                values_retimed.append(SYMBOL_LONG)
                line_bits.extend([b, b])

        # append trailing 0 if needed
        # the first data bit is always 1 => no leading 0
        if len(line_bits) % 2 == 1:
            values_retimed.append(SYMBOL_SHORT)
            line_bits.append(0)
        assert len(line_bits) == 36

        codes_retimed[button] = values_retimed

        line_bits = list(reversed(line_bits))
        data_bits = []
        while line_bits:
            match line_bits.pop(), line_bits.pop():
                case (1, 0):
                    data_bits.append(1)
                case (0, 1):
                    data_bits.append(0)
                case _:
                    assert False

        codes_bits[button] = data_bits

    codes_bits_txt = ''.join(
        f'{button} ' + ''.join(f'{x:d}' for x in bits) + '\n'
        for button, bits in codes_bits.items()
    )

    flipper_ir_txt = FLIPPER_IR_HEADER + ''.join(
        (
            f'name: {button}\n'
            + 'type: raw\n'
            + 'frequency: 38000\n'
            + 'duty_cycle: 0.390000\n'
            + 'data: '
            + ' '.join(f'{x:d}' for x in values)
            + '\n#\n'
        )
        for button, values in codes_retimed.items()
    )

    with open('codes/codes_decoded.txt', 'w') as cdf:
        cdf.write(codes_bits_txt)

    with open('codes/telekom_iptv.ir', 'w') as irfile:
        irfile.write(flipper_ir_txt)


main()
