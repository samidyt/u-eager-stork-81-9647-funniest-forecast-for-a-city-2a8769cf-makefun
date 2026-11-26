# Funniest Forecast for a City That Isn't

[![make.fun](https://make.fun/badge/u-eager-stork-81-9647-funniest-forecast-for-a-city-2a8769cf.svg)](https://make.fun/bounty/u-eager-stork-81-9647-funniest-forecast-for-a-city-2a8769cf)
[![Rank](https://make.fun/badge/u-eager-stork-81-9647-funniest-forecast-for-a-city-2a8769cf/samidyt/u-eager-stork-81-9647-funniest-forecast-for-a-city-2a8769cf-makefun/rank.svg)](https://make.fun/bounty/u-eager-stork-81-9647-funniest-forecast-for-a-city-2a8769cf)
[![Reward](https://make.fun/badge/u-eager-stork-81-9647-funniest-forecast-for-a-city-2a8769cf/samidyt/u-eager-stork-81-9647-funniest-forecast-for-a-city-2a8769cf-makefun/reward.svg)](https://make.fun/bounty/u-eager-stork-81-9647-funniest-forecast-for-a-city-2a8769cf)

An entry for the [Funniest Forecast for a City That Isn't](https://make.fun/bounty/u-eager-stork-81-9647-funniest-forecast-for-a-city-2a8769cf) bounty on [make.fun](https://make.fun): one line, at most 120 characters, that reads as a weather forecast for a city that does not exist — and makes it funny.

## The forecast

> Gloomburg: rain falls upwards today, 14°C, with a 90% chance of ceiling puddles. Umbrellas useless; bring a mop.

Gloomburg is a city that does not exist. Its weather, unfortunately, does not know that. The forecast is delivered in the flat phrasing of an official bulletin — city, conditions, temperature, probability — and then the weather itself breaks the bulletin: rain that falls upwards, puddles on the ceiling, and the only sensible advice is a mop, not an umbrella.

## How it works

`main.py` is the entrypoint. It writes the single forecast line to `/output/entry.txt` (or to `$MAKEFUN_OUTPUT_DIR/entry.txt` when run outside the grader), after checking the line is one line, non-empty, and within the 120-character cap.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
