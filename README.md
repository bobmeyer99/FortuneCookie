# Fortune Cookie

A random fortune cookie saying with a Chinese word and six lucky numbers, sent to UD Mobile or Pushover. Fortunes come from the free [ViewBits Fortune Cookie API](https://viewbits.com/docs/fortune-cookie-api-documentation) (no account needed). The Chinese word comes from a list of 40 built into the plugin, so it is not matched to the fortune. If ViewBits cannot be reached, one of 200 original built-in fortunes is used instead.

## Settings
- `send_day`: a day such as `Monday` (the default), or `every day`
- `send_time`: for example `9:00 AM`, or `off` for button only
- `delivery`: `UD Mobile` or `Pushover`
- `pushover_user_key`, `pushover_app_token`: Pushover only

**Crack a Cookie** sends one right away. If the eisy was off at the chosen time, the scheduled fortune is sent up to 2 hours late, otherwise skipped. The plugin avoids repeating the last 30 online fortunes, though an occasional repeat is possible. For UD Mobile, "Sent" means handed to the eisy; it cannot confirm the phone received it. Lucky numbers are just for fun.

