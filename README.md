# Fortune Cookie

A random fortune cookie saying with a Chinese word and six lucky numbers, sent to UD Mobile or Pushover. The 200 fortunes are original and built in, so no account or fortune service is needed. Sending still needs the internet.

## Settings
- `send_day`: a day such as `Monday` (the default), or `every day`
- `send_time`: for example `9:00 AM`, or `off` for button only
- `delivery`: `UD Mobile` or `Pushover`
- `pushover_user_key`, `pushover_app_token`: Pushover only

**Crack a Cookie** sends one right away. If the eisy was off at the chosen time, the scheduled fortune is sent up to 2 hours late, otherwise skipped. No fortune repeats until all 200 have been used. For UD Mobile, "Sent" means handed to the eisy; it cannot confirm the phone received it. Lucky numbers are just for fun.

## License

MIT. See LICENSE.md.
