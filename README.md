# Social Calendar Kit

A free, no-dependency tool that generates a **30-day Instagram content
calendar** for small businesses — caterers, salons, preschools, retail shops —
whose teams know their work but don't yet have a posting system.

Built and maintained by Parth Trivedi, a branding & marketing manager in
Rajkot, India, who trains small company teams to run their own social media.
Hooks and caption starters are in Hinglish, the way small-town Indian
businesses actually talk to customers.

## Quick start

```bash
python3 social_calendar.py --business caterer --city Rajkot
python3 social_calendar.py --business salon --city Surat --format csv > calendar.csv
python3 social_calendar.py --business preschool --format json
```

Each day gives you: content pillar, format (reel/carousel/photo/story),
a hook for the first 2 seconds, and a caption starter with a DM call-to-action.
Sundays are story-only, so a small team can actually sustain it.

## Why pillars?

Random posting dies in two weeks. Rotating six pillars — behind the scenes,
hero product/service, customer proof, team intro, offer/booking, education —
keeps the feed balanced without thinking from zero every morning.

## Roadmap

- [x] More business types (gym, cafe, clinic, coaching classes)
- [ ] Gujarati caption starters
- [ ] Festival/season overlay for Indian calendar
- [ ] Printable one-page checklist for shop counters

## Contributing

Issues and pull requests welcome — especially new business pillars from
people who run small teams. Run tests with `python3 -m pytest tests/`.

## License

MIT
