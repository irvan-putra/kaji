# A MikroTik topology scanner in a chat: the discussion, and the tools people already use

Markdown copy of https://vanipy.com/kaji/mikrotik-topology/ . Built with AI assistance (Instinct and
others). Not everything has been reviewed by Irvan.

Kaji / Research · 2 Dec 2026

A discussion in the public buildclub.ai Jakarta group, on 2 Dec 2026, began with someone sharing a
tool that scans a MikroTik network and draws its topology. The chat then moved to whether to trust
it and which tools people already use. This note cleans the discussion up, translates it from
Indonesian, and removes all names.

**Proven vs not.** This is a record of a chat plus a light check of public pages, not a review of
the tool. Nothing was installed or run, and the tool's own page was not opened. The chat is
paraphrased and translated, with no names and no quotes of individual people. Our own comments are
marked as ours. Open items are under "Unverified".

## How the discussion started

- **The post.** A participant shared a tool, [MikroTik Realtime Topology](https://mitop.nwl.my.id/),
  for people who still draw MikroTik network topologies by hand. As described in the post, one click
  scans the ISP link, MikroTik routers, switches, access points, PCs, printers, phones, tablets and
  smart TVs, shows ping status, and exports to a .drawio file.
- **The ask.** The poster offered it to anyone on a network team who might want to use it.
- **Why it exists.** Later in the thread the poster said it started because their boss pushed them
  to produce topology diagrams for many sites, and that turned into the idea of a portable app.

## How the group reacted

- **Irvan's reaction.** Impressed, and said it solves a personal annoyance for its maker. He said he
  hopes the group can meet so the tool can be seen in person.
- **The hesitation.** Irvan said he is curious but would not dare to run it, mainly because it is
  not open source.
- **A second participant's test.** They tried it in an isolated environment with antivirus and
  anti-malware running, and saw no warnings so far. Their MikroTik access for the test was
  read-only.
- **A joke.** Irvan said it would be cool, like a hacker movie or Iron Man, if diagrams appeared
  automatically and attacks showed up on them.

## The tools people already use

Two participants named what they use or used for the same job. The first column is what the group
said; the third is what we found on public pages on 2 Dec 2026. Only the pages named in Sources were
read, and only as far as the excerpts we saw.

| Tool                                                                                                                             | What the group said                                                   | What public sources say                                                                                                                                                                            |
| -------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [The Dude](https://citraweb.com/artikel_lihat.php?id=172)                                                                        | Two participants use it. One said it is not realtime.                 | MikroTik's own page lists The Dude Client under "Legacy Tools" and describes it as scanning subnets, drawing a map and alerting on service problems. Whether it is "not realtime" was not checked. |
| [Cacti](https://github.com/Cacti/cacti)                                                                                          | One said it responds better than The Dude.                            | Cacti is a graphing tool built on RRDtool, released under the GNU GPL v2. The comparison of responsiveness was not checked.                                                                        |
| [Spiceworks](https://community.spiceworks.com/t/network-monitor-end-of-life-connectivity-dashboard-suggested-replacement/970797) | One used it while it was free and stopped when it moved to the cloud. | A Spiceworks community thread is titled "Network Monitor End-of-Life". We did not read the thread in full, so the cloud move is the participant's account.                                         |
| [PRTG](https://prtg.cmedia.net.id/help/introduction_monitoring_with_prtg.htm)                                                    | One said it is about the only one they use now.                       | Paessler says PRTG has a free edition with 100 sensors, and about ten sensors per device is typical. Our arithmetic from that: roughly ten devices.                                                |

## The trust question

The thread turned on one point: how much do you trust a closed-source scanner that logs into your
network gear?

- **The group's two answers.** Irvan: he would not run it himself, mainly because it is closed
  source. The second participant: run it isolated, with security software on and a read-only
  account. Both are reasonable, and they cover different risks.
- **Our reading (ours, not the group's).** A read-only MikroTik account limits what the tool can
  change on the router, but not what it can read, such as device lists and configuration. An
  isolated test with no antivirus warnings is a weak signal, because security software does not flag
  every unwanted behavior. Open source would let someone read what it does with the credentials; it
  would not by itself prove the build you run matches the source.

## Unverified

- **The tool itself.** We did not see the tool, its page, its license or its source. Every claim
  about what it scans and exports is the poster's.
- **The tests.** The isolated-environment result is one participant's own report.
- **Tool comparisons.** The remarks that The Dude is not realtime, that Cacti is more responsive,
  and that Spiceworks left the free tier for the cloud are the participants' views.
- **Names.** People are not named, the poster is not named, and no individual is quoted. The tool is
  named and linked to the page the poster shared, because it is the subject; the poster can be found
  from it. The link is to the poster's own page, which we did not open. Irvan's own lines are marked
  as his.

## Sources

- **MikroTik, The Dude:** [mikrotik.com/thedude.php](http://mikrotik.com/thedude.php)
- **Cacti repository (license field):** [github.com/Cacti/cacti](https://github.com/Cacti/cacti/),
  and [the manual's license page](https://files.cacti.net/docs/html/LICENSE.html)
- **Spiceworks community thread:**
  [Network Monitor End-of-Life](https://community.spiceworks.com/t/network-monitor-end-of-life-connectivity-dashboard-suggested-replacement/970797)
- **Paessler, PRTG free edition:**
  [paessler.com, free vs licensed editions](https://www.paessler.com/monitoring/hardware/free-server-monitoring-tool)
