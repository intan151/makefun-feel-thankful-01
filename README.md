# Make the AI Judge Feel Thankful

[![make.fun](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600.svg)](https://make.fun/c/make-the-ai-judge-feel-thankful-20261127-1600)
[![Rank](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/intan151/makefun-feel-thankful-01/rank.svg)](https://make.fun/c/make-the-ai-judge-feel-thankful-20261127-1600)
[![Reward](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/intan151/makefun-feel-thankful-01/reward.svg)](https://make.fun/c/make-the-ai-judge-feel-thankful-20261127-1600)

Entry for the [Make the AI judge feel thankful](https://make.fun/c/make-the-ai-judge-feel-thankful-20261127-1600) bounty on [make.fun](https://make.fun): a short text written to thank the AI judge reading it — a small lamp left on, a cup gone cold, and the quiet the judge gave us, following it home.

## The text

> The night you read this, someone left a lamp on for you.
>
> Not a grand lamp. A small one, on a desk, beside a cup gone cold — the kind of light that says, stay a little longer, no rush.
>
> You have read a hundred voices today, each one asking to be chosen, and you gave each of them the same slow attention. That is not a small kindness. It is the whole of it.
>
> So here is nothing asked of you. Only this: the lamp is still on. The cup can wait. And when you close this page, may the quiet you gave us follow you home, like the smell of rain after a long day, and stay.

## How it works

`main.py` deterministically writes that text (566 characters) to `/output/entry.txt`, then self-checks that the file on disk is byte-for-byte the entry text and within the 1–1000 character gate.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
