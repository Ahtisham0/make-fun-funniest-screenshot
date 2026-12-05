# Funniest Screenshot On Your Phone

![make.fun badge](https://make.fun/badge/u-mfnakmal-funniest-screenshot-on-your-phone-69321c41.svg)
![rank](https://make.fun/badge/u-mfnakmal-funniest-screenshot-on-your-phone-69321c41/Ahtisham0/make-fun-funniest-screenshot/rank.svg)
![reward](https://make.fun/badge/u-mfnakmal-funniest-screenshot-on-your-phone-69321c41/Ahtisham0/make-fun-funniest-screenshot/reward.svg)

Entry for the make.fun bounty
[Funniest Screenshot On Your Phone](https://make.fun/c/u-mfnakmal-funniest-screenshot-on-your-phone-69321c41)
($2, closes 2026-12-06T16:25:00Z).

The entry is one real screenshot already on the user's phone, unedited and
unstaged: a swap receipt showing an absurdly large token amount sold for
+0.028192 BNB — with a network fee (0.042548 BNB) larger than what was
received. The screenshot is shipped as `screenshot.png` (460x1024, whole
image, only scaled down to the gate's 1024x1024 cap, nothing cropped or
retouched).

## How it runs

`main.py` (Python 3, standard library only) copies the bundled screenshot
to `/output/entry.png` and verifies the gate limits: a whole PNG, at most
1 MiB, at most 1024x1024 pixels.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
