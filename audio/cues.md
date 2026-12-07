# Sergeant Stubby - soundtrack cue sheet

All sound is original: synthesized in numpy/scipy by `sfx_gen.py` / `instruments.py`, placed by `sfx.py` / `music.py`, mixed by `mix.py`.
Voice = `voice/voice.wav`, gain only (no EQ, no compression, no pitch).

## Files
| file | content |
|---|---|
| `mix.wav` | final mix, 48 kHz, stereo, 24-bit, 3,104,094 samples = 64.669 s |
| `stem_voice.wav` / `stem_music.wav` / `stem_sfx.wav` | stems at mix gain (they sum to the mix before the master limiter) |

## Master loudness (own BS.1770-4 meter)
- Integrated **-14.0 LUFS**, true peak **-1.2 dBTP**, LRA 2.7 LU, max momentary -9.0 LUFS, max short-term -12.3 LUFS
- Stems: voice -13.8 LUFS, music -24.2 LUFS, sfx -33.5 LUFS (voice gain +6.65 dB, same gain on every stem)
- Master limiter (4x oversampled look-ahead, ceiling -1.2 dBTP): max gain reduction 5.26 dB, active (>0.1 dB) on 15.61 % of samples, >0.5 dB on 7.08 %

ffmpeg ebur128 cross-check:
```
Summary:
  Integrated loudness:
    I:         -14.0 LUFS
    Threshold: -24.1 LUFS
  Loudness range:
    LRA:         2.7 LU
    Threshold: -34.1 LUFS
    LRA low:   -15.4 LUFS
    LRA high:  -12.7 LUFS
  True peak:
    Peak:       -1.2 dBFS
```

## Voice on top: per-section loudness (LUFS, integrated per stem, at mix gain)
bed = music + sfx. margin = voice - bed (integrated over the section). speech median / p10 = median and 10th percentile of the 400 ms momentary margin (voice - bed) over windows centred on spoken words.

| section (shots) | time s | voice | music | sfx | bed | margin LU | speech median LU | speech p10 LU |
|---|---|---|---|---|---|---|---|---|
| hook | 0.00-3.91 | -13.3 | -23.0 | -43.3 | -23.0 | 9.7 | 9.3 | 2.7 |
| setting | 3.91-13.36 | -13.0 | -23.6 | -30.6 | -22.8 | 9.7 | 9.7 | 3.4 |
| action | 13.36-36.02 | -13.6 | -23.7 | -34.2 | -23.4 | 9.7 | 9.6 | 4.2 |
| burst (dropout) | 36.02-39.80 | -13.7 | -46.4 | -31.3 | -31.3 | 17.6 | 17.8 | 12.9 |
| return | 39.80-40.42 | -18.0 | -29.9 | -45.7 | -29.8 | 11.8 | 11.8 | 3.6 |
| bowl | 40.42-46.34 | -13.4 | -24.9 | -37.3 | -24.7 | 11.3 | 11.4 | 4.7 |
| consequence | 46.34-51.59 | -14.6 | -25.1 | -36.0 | -24.8 | 10.2 | 8.9 | 7.4 |
| callback | 51.59-64.67 | -14.6 | -25.7 | -35.3 | -25.3 | 10.6 | 9.6 | 4.7 |

## Music map (original march, Bb major, 120 bpm: quarter note = footfall)
Music target per section, LU under the voice (after a -3 dB speech duck keyed from words.json): hook -9.5, setting -10.5, action -10.0, return -12.0, bowl -11.5, consequence -10.5, callback -11.0. Applied section gains (dB): hook -12.4, setting -8.9, action -9.6, return -11.9, bowl -10.8, consequence -8.3, callback -10.8, dropout -9.6.

Rides (music only, dB): 3.30-3.85 s -3.0, 35.40-35.95 s -4.0, 63.70-64.20 s -3.0 - so quiet sentence-final words stay on top and the band blooms in the gaps after them.

| time s | frame | music |
|---|---|---|
| 0.00 | 0 | hook: theme A1-A2 tutti, 7 whistlers, tuba/after-beats/snare; snare fill 3.0-3.95 under 'killed eight people.' |
| 4.45 | 134 | setting: theme A1-A2 light (glock + fife, tuba on 1/3, horns on 2/4, light snare) |
| 8.40 | 252 | full band: theme A3-A4 (cymbal) under the great vat holding thousands of barrels of porter |
| 12.45 | 374 | action marches: ship, deck salute, trench warning, spy watch (theme repeats) |
| 34.85 | 1046 | action: snare roll crescendo into the dead stop on the spy chase |
| 36.02 | 1081 | DEAD STOP on the chase - music silent through grab and hold |
| 39.80 | 1194 | warm return: pad Bb - Eb/Bb - Bb - F7, soft low brass, vibes as soldiers arrive |
| 40.55 | 1216 | analogy: music-box theme A1 over the smoke-alarm analogy |
| 52.00 | 1560 | consequence: parade march returns, 6 whistlers, theme A1-A4 |
| 60.30 | 1809 | callback: relaxed swung version, laid-back vibes melody, walking pizzicato bass, brushes |
| 64.20 | 1926 | final Bb chord on the last salute, rings out to 64.67 |

## SFX events
Level convention: every EVENT has a naive level (LU vs the voice stem, as the event's max momentary loudness); applied = naive - 6 dB (standard mix rule) + distance/intensity offsets. BEDS are integrated loudness, not reduced. 'mix LUFS' = the event's max momentary loudness in the final mix (voice stem = -13.8 LUFS integrated).

| # | time s | frame | cue | what | naive LU | applied LU | mix LUFS | pan |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.000 | 0.0 | amb_farm (bed, integrated) | parade/camp air: breeze, birds (hook-setting) | -29 | -29.0 | -42.8 | +0.00 |
| 2 | 3.914 | 117.4 | family_murmur | camp troops murmur | -10 | -16.0 | -30.0 | +0.00 |
| 3 | 9.136 | 274.1 | warning_clank | drill boots / bugle-stand clank | -7 | -13.0 | -26.8 | +0.00 |
| 4 | 12.195 | 365.9 | release_clank | salute: soft drum tap + collar tag clink | -10 | -16.0 | -29.8 | +0.00 |
| 5 | 17.788 | 533.6 | exploded_hit | coal bin pop-out: soft thud + coal rattle | -6 | -12.0 | -25.8 | +0.00 |
| 6 | 19.005 | 570.1 | house_wreck | caught on deck: sea wind whoosh | -5 | -11.0 | -24.8 | +0.00 |
| 7 | 21.930 | 657.9 | doors_smash | trench air: distant wind | -5 | -11.0 | -24.8 | +0.00 |
| 8 | 26.384 | 791.5 | fall_whistle | gas warning race: barking-run whoosh | -6 | -12.0 | -25.8 | +0.00 |
| 9 | 27.749 | 832.5 | cat_bell | distant shell whistle clink (gentle, far) | -16 | -22.0 | -35.8 | +0.20 |
| 10 | 36.020 | 1080.6 | amb_blast (bed, integrated) | low chase rumble bed (spy chase, gentle) | -18 | -18.0 | -31.8 | +0.00 |
| 11 | 37.800 | 1134.0 | impact_boom | spy grabbed: soft thud, then quiet | -12 | -18.0 | -31.8 | +0.00 |
| 12 | 39.800 | 1194.0 | amb_farm2 (bed, integrated) | warm air returns (analogy-hospital-parade-museum) | -30 | -30.0 | -43.8 | +0.00 |
| 13 | 40.418 | 1212.5 | squeeze_creak | smoke alarm chirp creak | -9 | -15.0 | -28.8 | +0.00 |
| 14 | 42.596 | 1277.9 | hands_strain | dog running circles whoosh | -10 | -16.0 | -29.8 | +0.00 |
| 15 | 46.339 | 1390.2 | chickens_gone | hospital quiet murmur | -13 | -19.0 | -33.1 | +0.00 |
| 16 | 46.339 | 1390.2 | survived_clank | museum quiet clanks | -11 | -17.0 | -30.8 | +0.00 |
| 17 | 52.773 | 1583.2 | empty_swell | parade swell | -10 | -16.0 | -29.8 | +0.00 |
| 18 | 54.236 | 1627.1 | empty_pop | medals clink pop | -5 | -11.0 | -24.8 | +0.00 |
| 19 | 60.556 | 1816.7 | crater_steps | footsteps on parade street | -16 | -22.0 | -35.8 | +0.00 |
| 20 | 61.356 | 1840.7 | theatre_step | quiet footstep 2/3 on parade street | -16 | -22.0 | -35.8 | +0.20 |
| 21 | 62.156 | 1864.7 | theatre_step | quiet footstep 3/3 on parade street | -16 | -22.0 | -35.8 | +0.00 |
| 22 | 63.769 | 1913.1 | final_chime | soft triangle chime on the final chord | -12 | -18.0 | -31.8 | +0.30 |
