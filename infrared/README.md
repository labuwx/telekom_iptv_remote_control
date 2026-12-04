### Infrared remote control codes for Magyar Telekom's legacy IPTV set-top boxes

# The signal
 * 38 kHz carrier with ~39% duty cycle, on–off keying modulated
 * Manchester line coding, 12 carrier cycle (~315 μs) long line bits
 * 18 data bits, first bit is always 1
 * code repeated every 100 ms (~88 ms long pauses)
 * does not match any common IR protocol

 # Files
  * `codes/telekom_iptv.ir`: [Flipper IR file](https://developer.flipper.net/flipperzero/doxygen/infrared_file_format.html) for the Flipper Zero, also for some smartphone [apps](https://f-droid.org/en/packages/org.nslabs.ir_blaster/)
  * `codes/codes_decoded.txt`: the 18 bit code of each button
  * `captures/codes_raw_measured.txt`: the captured signals, demodulated by an IR receiver IC but without retiming
  * `captures/iptv_remote_OK_button_long_press.sr`: raw signal captured on the transmitter LED's leads, for timing measurements, (sigrok file)
