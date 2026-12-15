# Single copies: everything I run that has no second copy

Markdown copy of <https://vanipy.com/kaji/single-copies/> . Built with AI assistance (Instinct and others). Not everything has been reviewed by Irvan.

Kaji / Research · 15 Dec 2026

On 15 December 2026 Biznet Gio Cloud went down and its own backup services went down with it; the demo hosted there stopped answering. That is the case every backup argument is about, so this page asks one question of everything I run: if this disappears tonight, does a copy exist anywhere else? Seven things do not. This is a read-only audit: nothing was changed, moved, deleted or paid for. **Checked 15 Dec 2026.**

**How it was checked.** Live on the day: the public GitHub API for account and repository state, domain registration records (RDAP) for the four names, and the raw files of the Naung, Kokok and vnproject repositories. Everything else comes from the work records. Two limits: the GitHub connection reported itself as not connected, so no private repository could be opened; and the Biznet console is inside the outage, so the Naung settings are described from its repository rather than from the console. Both are repeated under Not checked.

**The answer in one line.** All the code, every note and every published page live in one GitHub account with no copy anywhere else. The only backup of every app signing key sits in that same account, and the passwords that open it cannot be read back. The four domain names are held by three registrar accounts that nobody has written down. Each of those is fixable for free.

## 1. All the code and notes, in one GitHub account

- **What it is.** 78 public repositories, confirmed live. Between them: the source of every Android app, every Kaji note, the himpun wiki, and every page served from vanipy.com, including this one.
- **Where it lives.** github.com/irvan-putra, and nowhere else. No mirror on another host, no export on a disk, no scheduled job that copies anything out. The largest are fantasi at 176 MB and kaji at 107 MB.
- **What losing it costs.** Months of work, and the only written record of why any of it was built the way it was. Every vanipy.com link given to anyone breaks at once, because those pages are served straight out of these repositories. Losing the account and losing the code are the same event.
- **Has a restore been tested?** Not applicable in the usual sense; a repository is already a copy of itself. The gap is that there is only one of it.

Options:

- **A. Mirror every repository to a second free host.** Cost Rp0 on a free plan at a service like GitLab. Codeberg is not one: its July 2026 terms change forbids projects that mostly consist of code written by generative-AI tools, which is what these repositories are. Forgejo, the software Codeberg itself runs, can be self-hosted later and carries no such instance rule. Effort about an hour the first time, then a monthly refresh. Needs a second account and either a computer or an agent with push access. Limit: a mirror nobody refreshes drifts out of date, and private repositories need a private mirror, so the keys travel too.
- **B. Download GitHub's own archive of the account a few times a year.** Cost Rp0 plus whatever space exists. Effort about 20 minutes each time plus a reminder. Needs somewhere to put several gigabytes that is not the same account. Limit: a snapshot, only as fresh as the last download, and clumsy to restore one repository from.
- **C. Leave it as it is.** Cost Rp0. Limit: one login holds everything; a locked or lost account takes the code, the notes, the keys and the pages in the same minute.

## 2. The signing keys for every app

- **What it is.** Every Android app is signed with a key. Lose the key and the app can never be updated in place again: only republished under a new identity, with everyone uninstalling first. There are 23 keys, stored encrypted in one private repository, cadang.
- **Where it lives.** That repository is in the same GitHub account as item 1. The passwords that unlock the files were saved into the assistant's vault, and a saved password there cannot be shown back to anyone, only used or replaced.
- **What losing it costs.** Every app shipped stops where it is: no fixes, no new versions. It is the one loss here that cannot be worked around by starting again.
- **Has a restore been tested?** Yes, once, on 23 November 2026, when all 23 keys were put in and read back. Not since.

Options:

- **A. Print the encrypted key files as QR sheets, passwords on paper.** Cost about Rp20,000 for paper and printing. Effort an hour, mostly checking the printouts scan back. Needs a printer and a place for the paper that is not the room with the phone. Limit: paper burns, fades and gets thrown out, so it needs a yearly look.
- **B. Encrypted files on the phone, passwords in a password app you control.** Cost Rp0; a free app like KeePassDX is enough. Effort an hour. Needs installing one app. Limit: files and passwords travel in the same bag, so a stolen phone takes both.
- **C. Both: files on the phone, passwords on paper.** Cost about Rp20,000. Effort two hours. Needs a printer and one app. Limit: two things to keep instead of one, and neither updates itself.
- **D. Leave it as it is.** Cost Rp0. Limit: if the vault entry and the GitHub account are both unreachable, the keys are gone and every installed app is frozen with them.

## 3. The four domain names

- **What it is.** vanipy.com, every page on it; vnproject.id, the visual novel community's; hackathonmerdeka.id and code4nation.id from the 2015 events.
- **Where it lives.** Three registrar accounts, never recorded in the notes. vanipy.com at Porkbun. vnproject.id registered at PT Jagat Informasi Solusi through belidomain.id, with its name servers at Porkbun, so registration and DNS sit in two places. The two .id hackathon names at PT Infinys through kilatdomain.id. Expiry read live: vnproject.id on 17 February 2027, the nearest; the two hackathon names in August 2027; vanipy.com on 7 September 2027.
- **What losing it costs.** A domain cannot be copied, only kept. If vanipy.com lapses, every link ever handed out stops working and someone else can register the name. If vnproject.id lapses, the community loses its address, and it expires first.
- **Has a restore been tested?** Not applicable. What matters is whether the controlling account could be recovered, and nobody has written down how.

Options:

- **A. Write down each registrar's login and recovery codes, on paper and in the vault.** Cost Rp0. Effort about 30 minutes. Needs logging into three accounts. Limit: a recovery code is useless if the email behind it is also unreachable, so that email needs the same treatment.
- **B. Turn on automatic renewal and the transfer lock at all three.** Cost Rp0 today; renewals are roughly Rp150,000 to Rp250,000 a name a year, paid anyway. Effort about 20 minutes. Needs a working card on file at each registrar. Limit: automatic renewal fails quietly when a card expires, which is how most domains are lost.
- **C. Keep relying on the monthly reminders.** Cost Rp0. Limit: a reminder is not a recovery path. It announces a date; it does not get into a lost account or save a missed name.

## 4. The Naung demo's keys and settings

- **What it is.** The bot accounts' passwords, the Midtrans sandbox keys, the Fenrir key, the owner invite, the public address: set as service settings in the Biznet console and written down nowhere else.
- **Where it lives.** Inside Biznet Gio, the provider being ransomed today. The three bot accounts also keep their keys on the server's own disk.
- **What losing it costs.** The demo returns with new bot addresses and a new Visitors group, and the sandbox keys have to be issued again from Midtrans. Half a day, plus telling anyone who joined that the group changed.
- **Has a restore been tested?** No. Nothing has ever been restored from Biznet, and there is nothing to restore from: the settings exist in one console.

Options:

- **A. Write into the repository which settings exist and where each value comes from, never the values.** Cost Rp0. Effort about 20 minutes. Needs a go-ahead. Limit: a rebuild becomes mechanical, but the values still exist only at Biznet.
- **B. Also keep the actual values in the vault, so a rebuild needs nothing reissued.** Cost Rp0. Effort about 10 minutes. Needs the values entered once. Limit: more secrets in one vault.
- **C. Rebuild from scratch when it happens.** Cost Rp0 until the day. Limit: new identities, new keys, a new group, and no way to reach the people in the old one.

## 5. The Naung chat, stock and orders

- **What it is.** Everything visitors have said and bought since 23 November. The server only keeps it if a private data directory is configured, and the current deployment was rebuilt without one, so the live state exists in the running server and nowhere else.
- **Where it lives.** In the container, inside Biznet. A restart wipes it, which is what happened on 11 December. Chats from before 23 November are safe, scraped and committed to the repository under `archive/2026-11-23/`.
- **What losing it costs.** The demo resets to an empty shop, which has already been accepted: the demo can be reset at any time.
- **Has a restore been tested?** Yes, on 23 November, when the old chats were replayed into a fresh server and came back. That is the only restore of anything in this audit that has ever been run.

Options:

- **A. Leave it as it is.** Cost Rp0. Limit: the next restart wipes it again. Nothing is lost that would be missed, and the page should keep saying so.
- **B. Save a copy into the repository once a day, encrypted.** Cost Rp0, a few kilobytes in an existing repository. Effort about an hour of agent work. Needs a go-ahead. Limit: another scheduled job to keep working, and the copy is only ever as fresh as yesterday.
- **C. Turn persistence back on with a disk at Biznet.** Cost Rp4 an hour for one gigabyte, roughly Rp2,900 a month. Effort a redeploy. Limit: the same provider that is down today, so not a second copy, and the exact thing that blocked deployments the last time it was on.

## 6. The key that signs the alarm feed

- **What it is.** Kokok's alarms are published as one small encrypted file in the public repository, signed with a key the phone checks before it rings. The file is there today; the key exists only in GitHub's secret store and cannot be exported.
- **What losing it costs.** Re-pairing the phone, five minutes, and no alarm until it is done. On a morning when the alarm matters, that is the whole cost.

Options:

- **A. Leave it.** Cost Rp0. Limit: a lost key means re-pairing, which is only noticed when an alarm does not ring.
- **B. Keep a copy of the key in the vault as well.** Cost Rp0, five minutes, needs a go-ahead to copy it out of GitHub. Limit: the key then lives in two systems, a slightly wider surface for something that only signs alarms.

## 7. The phone

- **What it is.** Photos, chats, and the data inside the apps. Menit's usage history and Bidik's captures never leave the phone by design. Whether the phone backs up anywhere was not checked.
- **What losing it costs.** If the phone is lost, stolen or broken and nothing backs up, those are gone. The photos are probably the largest personal loss on this page, and the one item here that could not be seen at all.

Options:

- **A. Check what Google's phone backup covers, and turn it on.** Cost Rp0 inside the free 15 GB, more if photos do not fit. Effort about 20 minutes on the phone. Limit: photos are often left out of the app-data backup, so that part needs checking on its own.
- **B. Copy the photos to a computer or a disk once a year.** Cost Rp0 if the hardware exists, otherwise the price of a disk. Effort an hour a year. Needs a computer, which is not visible on the account. Limit: manual, so it slips in the year it is needed.
- **C. Leave it.** Cost Rp0. Limit: one device holds the only copy of everything on it.

## Where the notes disagree with what can be seen

- **The fantasi tile cache.** The notes say a 795 MB cache of map tiles is kept on a separate branch of the fantasi repository. Today that repository has one branch, main, and totals 176 MB, so the cache is not there. Either it moved somewhere not visible or it was deleted. It matters because it was generated with Fenrir credit, and that credit is spent.
- **The Naung page's own claim.** The repository README tells visitors that replies are checked about once an hour. The watch runs once a day. The page should say what is true.
- **The registrar picture.** The notes record expiry dates for four domains and no registrars at all. In reality there are three registrar accounts, and vnproject.id is registered at one company while its DNS sits at another.
- **The GitHub connection.** The notes say a saved GitHub credential has been in standing use since 15 November and was used on 11 December. Today the connection reports itself as not connected. One of the two is wrong, and it affects deployments, not only this audit.

## Not checked

Gaps in the audit, not findings. None of them should be read as "there is no copy".

- Whether the Naung server currently has a private data directory configured. The console is inside the outage, so this is inferred from deployment history and the 11 December reset, not read.
- The contents of any private repository, including cadang. Only the records say what is in them.
- Whether any personal files exist in a cloud account. Nothing in the records suggests one, and an empty search would not prove there is none.
- Whether the phone backs up, and what that backup includes.
- Whether the fantasi cache was moved or deleted, and where to.
- The current renewal price of each of the four domains. The range quoted is a rough figure, not a quote.
- Whether the two .id hackathon domains still have any content anywhere. code4nation.id did not answer at all on the day.
- Biznet Gio's own status page, which failed to load when checked at 10:55, so the outage details come from earlier checks the same morning rather than from the page itself.

## Sources

All read on 15 December 2026.

- GitHub, [account](https://api.github.com/users/irvan-putra), and repository state for [fantasi](https://api.github.com/repos/irvan-putra/fantasi), [kaji](https://api.github.com/repos/irvan-putra/kaji) and [naung](https://api.github.com/repos/irvan-putra/naung)
- Naung, [README](https://raw.githubusercontent.com/irvan-putra/naung/main/README.md), [state-store.js](https://raw.githubusercontent.com/irvan-putra/naung/main/state-store.js), [server.js](https://raw.githubusercontent.com/irvan-putra/naung/main/server.js), [pay.js](https://raw.githubusercontent.com/irvan-putra/naung/main/pay.js), [dc.js](https://raw.githubusercontent.com/irvan-putra/naung/main/dc.js), [archived chats](https://api.github.com/repos/irvan-putra/naung/contents/archive/2026-11-23)
- Kokok, [alarm feed](https://raw.githubusercontent.com/irvan-putra/kokok/main/feed/feed.json)
- RDAP registration records: [vanipy.com](https://rdap.org/domain/vanipy.com), [vnproject.id](https://rdap.org/domain/vnproject.id), [hackathonmerdeka.id](https://rdap.org/domain/hackathonmerdeka.id), [code4nation.id](https://rdap.org/domain/code4nation.id)
- The sites: [vanipy.com](https://vanipy.com/), [vnproject.id](https://vnproject.id/), [hackathonmerdeka.id](https://hackathonmerdeka.id/)
- The rule this page measures against, written the same day: [3-2-1 backups](https://vanipy.com/kaji/backup-3-2-1/)
- Codeberg's terms change and what it forbids: [Protecting our FLOSS commons from LLMs](https://blog.codeberg.org/protecting-our-floss-commons-from-llms.html)
