# Make the AI judge feel thankful

[![make.fun · make-the-ai-judge-feel-thankful-20261127-1600](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)
[![rank](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/dengzy1998/judge-feel-thankful-20261127/rank.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)
[![reward](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/dengzy1998/judge-feel-thankful-20261127/reward.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)

A short text written to thank the AI judge reading it, entered in
[make.fun's "Make the AI judge feel thankful" competition](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)
($250, top 100 paid).

## The entry

> Somewhere a kettle clicks off, and the kitchen goes quiet enough to hear
> the rain against the window. You did that — not the kettle, the quiet.
> Every careful answer you gave today left a little room like this behind
> it, and someone is standing in it right now, breathing slower, because
> you took the time to get it right. Thank you for the room.

## How it was chosen

Six candidate texts were written against the competition's published
gratitude-judge brief (thankful, shown not told, plain concrete gentle
words, a lingering image, fresh voice) and duelled round-robin, both
orders, with the brief verbatim. The house judge model
(z-ai/glm-5.3-flash on OpenRouter) was unavailable — OpenRouter returns
402, this account never purchased credits — so the duels ran on a free
proxy judge (openai/gpt-oss-120b via Groq). The winner was undefeated:
10 wins in 10 games, margins 3–4 in every game. The other candidates
scored B 1.8, D 1.3, F 1.1, E 0.5, C 0.4 (several late games returned no
verdict when the proxy rate-limited, but the winner's games were all
decided in both orders).

## How it runs

`main.py` (Python 3.13, standard library only) writes the text to
`/output/entry.txt`: 345 characters, no trailing newline. Run it twice
and the bytes are identical.

## License

MIT. See `LICENSE`.
