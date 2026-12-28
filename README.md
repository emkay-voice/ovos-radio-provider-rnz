# <img src='https://raw.githubusercontent.com/emkay-voice/ovos-radio-provider-rnz/main/icon.png' card_color='#880E4F' width='50' height='50' style='vertical-align:bottom'/> RNZ radio

New Zealand's public radio for
[ovos-media-provider-radio](https://github.com/emkay-voice/ovos-media-provider-radio): **RNZ National** and **RNZ Concert**, with their programmes
about a week ahead. Made for [Emkay](https://emkay.ai), works on any OpenVoiceOS.

To ask what is on, install [ovos-skill-radio](https://github.com/emkay-voice/ovos-skill-radio) too: the stations play without it.

This is an alpha. It is not made or approved by RNZ.

## Examples

- "What is on RNZ National?", "what is on RNZ Concert tomorrow at 20?"
- "When is Nine to Noon on the radio?"
- "Play RNZ National"

## How to use it

Install it, and turn it on in the control panel under *Library → Radio → Providers*.

## You turn it on yourself

RNZ publishes its [programme schedules](https://www.rnz.co.nz/national/schedules) as XML under
[Creative Commons BY-ND 3.0 New Zealand](http://creativecommons.org/licenses/by-nd/3.0/nz/), and its
[terms](https://www.rnz.co.nz/about/legal) let software use them when

- programmes, times and other information aren't changed,
- *Radio New Zealand Limited* is credited, with a link to [www.rnz.co.nz](https://www.rnz.co.nz),
- it doesn't look as if RNZ stands behind it, and its logos aren't used.

So titles and times are shown just as RNZ wrote them, and a text too long to show whole is left out instead of cut. The music on the
stations is for personal, non-commercial listening.

The provider is off until you have read that and turned it on. It

- reads RNZ's own files, one a day for each station,
- keeps the programmes on your device, for your own use,
- passes nothing on, and puts nothing on the net again.

The sound comes straight from the station's own address. Whether all this is right for you is yours to judge. This is not legal advice.

## Without the control panel

This provider is turned on in the radio's settings, `~/.config/mycroft/media_providers/radio.json`,
by its name `rnz` in `accepted`. It has no other settings.

First read [RNZ's terms](https://www.rnz.co.nz/about/legal), [Creative Commons BY-ND 3.0 New
Zealand](http://creativecommons.org/licenses/by-nd/3.0/nz/) and [You turn it on yourself](#you-turn-it-on-yourself) above.
Turning it on means you have read and accept them:

```json
{
  "accepted": ["rnz"]
}
```

Make the file if it isn't there. If it is, add your line inside its `{ }` and keep the rest. If there already is
an `accepted`, add the name to its list. Restart OpenVoiceOS afterwards. Take the name out of the list to turn it off again.

## In a browser

The programmes can't be read by other web pages. In Emkay in a browser the stations can be played, and the programmes are borrowed from the
radio skill in the house, when you have an Emkay Home.

## Languages

The programmes are in English and some Māori. The terms are explained in Emkay's 14 languages; everything except English and Danish is machine translated.

## Tags

#radio #radioguide #newzealand #emkay

## Questions and ideas

Ask or share an idea in [Store & Skills](https://github.com/orgs/emkay-voice/discussions/categories/store-skills) in Emkay's discussions – reading needs no account. Something that doesn't work goes in this repo's [issues](https://github.com/emkay-voice/ovos-radio-provider-rnz/issues).

## License

Apache-2.0. Made by [emkay-voice](https://github.com/emkay-voice), maintained by Andreas Lorensen. That is the provider. The programme schedules are by Radio New Zealand Limited ([www.rnz.co.nz](https://www.rnz.co.nz)), CC BY-ND 3.0 NZ.
