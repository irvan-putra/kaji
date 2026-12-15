# 3-2-1 backups: what three copies buy, and what they do not

Markdown copy of <https://vanipy.com/kaji/backup-3-2-1/> . Built with AI assistance (Instinct and others). Not everything has been reviewed by Irvan.

Kaji / Research · 15 Dec 2026

The starting point was a vendor post he sent: Kingston's Indonesian explainer of the 3-2-1 backup method. The rule itself is about twenty years old, three numbers long, and mostly right. What is worth writing down is which failures each of the numbers covers, which ones it never covered, and what it takes for a person with one laptop and one phone rather than a company with a tape library. **Checked 15 Dec 2026.**

**Proven vs not.** The source he sent is a vendor blog, and the third copy it recommends is a product the same company sells, which is worth knowing before reading its emphasis. Every factual claim below carries a link. Where a paragraph is reasoning rather than a source, it says "our reading". The cost figures were read from the providers' own pricing pages on 15 Dec 2026, and the arithmetic on them was done here. What could not be checked is listed under Unverified, including the book the rule is usually attributed to.

## The post he sent, and what it says

- Kingston Technology, in Indonesian, dated January 2025, and framed as a defence against ransomware: [Metode Pencadangan Data 3-2-1](https://www.kingston.com/id/blog/data-security/321-data-backup-method).
- Its three bullets: three copies of the data (the original plus two backups); two different kinds of storage medium, with an internal hard disk and an external SSD as the example; one copy kept outside the organisation, ideally isolated from the internet and physically separate from the backups on site.
- It already goes past the classic rule. It asks for the off-site copy to be air-gapped, and recommends one of its own encrypted USB SSDs for that copy.
- It recommends scheduling backups daily or weekly, and says backups should be tested regularly so that they can be restored quickly.
- What it does not give: how far back the copies should go, what happens when a deletion or an encryption reaches every copy at once, who else can reach the cloud copies, any cost, and any procedure for the test it recommends.

Our reading: read as a product page, the emphasis makes sense. The first two copies are things most readers already have; the third is the one Kingston sells hardware for. That does not make the advice wrong. It makes the weighting predictable.

## Where the rule comes from

The version most people met is in a US-CERT paper, [Data Backup Options](https://www.cisa.gov/sites/default/files/publications/data_backup_options.pdf), written by Paul Ruggiero and Matthew Heckathorn for Carnegie Mellon and published in 2012. It states the rule in three lines and footnotes it to page 207 of Peter Krogh's _The DAM Book: Digital Asset Management for Photographers_, second edition, O'Reilly, 2009.

Krogh's own account, in a [2021 interview](https://www.backupwrapup.com/peter-krogh-who-coined-the-3-2-1-rule-on-our-podcast/), is that he coined the phrase while writing the first edition of that book, and that he did not invent the idea of three copies with one off-site; he named it. In the same interview he says two hard drives on the same network are still exposed to many of the same risks, which is a fair warning about the middle number coming from the person who wrote it.

So the rule comes from professional photography in the mid-2000s, where the failures to survive were a dead drive, a stolen bag, a flood or a fire, and where the copies were physical things you carried. Our reading: that origin explains both what the rule says and what it leaves out. It is a rule about copies of files, written before ransomware hunted backups, before sync made a deletion instant everywhere, and before most people's second copy was somebody else's disk.

## What each number is for

| Number     | The failure it answers                                                  | What it assumes                                                                |
| ---------- | ----------------------------------------------------------------------- | ------------------------------------------------------------------------------ |
| 3 copies   | One copy is destroyed, unreadable or unavailable when you need it       | That the copies fail independently, and that you find out before you need them |
| 2 media    | One class of hardware fails, or one device is lost, stolen or dropped   | That the medium is a good stand-in for independence                            |
| 1 off-site | Fire, flood, theft, a power event, or anything else that takes the room | That the off-site copy is reachable and readable once the room is gone         |

Our reading on the middle number: in 2005, a different medium was the practical way to buy a different failure mode, because an external drive and a tape had different electronics, different connectors and different ways to break. In 2026 most personal copies are the same kind of object: flash on a phone, flash in a laptop, and somebody else's disk in a data centre reached through the same account. What "2" should buy now is two independent failure domains and, more importantly, two independent sets of credentials, so that one stolen password cannot delete both. A second SSD bought for the purpose buys less than a second provider with a different login.

## What the rule does not cover

| Failure                             | Why three copies do not stop it                                                                                                                                                                                                                                       | What does                                                                                                                 |
| ----------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------- |
| A deletion or encryption that syncs | The copies are kept in step by the same service. Google's own guide says that with backup on, deleting a photo removes it from the account, the phone and every synced device. Apple puts it in one line: changes made on one device change on the others.            | Versioning or retention on the backup, so a delete cannot reach the older versions; a copy that is not joined to the sync |
| Ransomware that reaches the backups | CISA says to keep backups offline because many variants look for accessible backups and delete or encrypt them. In a Sophos survey of 2,974 organisations hit by ransomware, 94% said the attackers tried to compromise backups, and 57% of those attempts succeeded. | One copy the running machine cannot reach: unplugged, on separate credentials, or immutable                               |
| Silent corruption                   | A copy can exist, be the right size, and be unreadable. Nothing in the rule checks it.                                                                                                                                                                                | Checksums, and reading the data back, not just listing it (see "How to tell that a backup restores")                      |
| Time                                | The rule counts copies, not history. Time Machine keeps hourly backups for a day, daily for a month and weekly for earlier months, and deletes the oldest when the disk fills. Backblaze's personal backup includes one year of version history.                      | A decision about how far back you need, and a tool that keeps it                                                          |
| Keys                                | An encrypted backup is only a backup if the password survives. Apple's Time Machine instructions say the backup password is needed to restore.                                                                                                                        | The password stored somewhere that is not the laptop, and not only in a password manager that syncs to it                 |
| Restore time                        | Three copies say nothing about how long a restore takes, or whether you know how to do it.                                                                                                                                                                            | A rehearsal (see below)                                                                                                   |
| Access                              | If the same account can delete the original and the backup, the count does not help.                                                                                                                                                                                  | Separate credentials for the backup account; immutability where it is offered                                             |
| Completeness                        | A copy can be smaller than you think. With Optimize Mac Storage, Apple keeps smaller versions of photos on the Mac and the originals in iCloud, so a backup of that Mac is not a backup of the originals.                                                             | Check size and file count against the source, not just that a backup ran                                                  |

## The extensions: 3-2-1-1-0, offline and immutable

Veeam publishes the version most vendors now repeat: three copies, two media, one off-site, one copy offline, air-gapped or immutable, and zero errors ([best practice guide](https://bp.veeam.com/vbr/1_Assessment/A_Infra_Overview/infra_overview.html)). The extra "1" and the "0" are the parts the 2009 rule does not have.

The three words in the fourth position are not the same thing, and the difference matters when you are choosing:

- **Offline** means the copy is not reachable with the credentials a running system has. It can still sit in a data centre.
- **Air-gapped** means it is physically disconnected, which is what the Kingston post recommends and what an unplugged external drive gives you.
- **Immutable** means it cannot be changed or deleted for a period, by anyone. Amazon's object storage makes the strongest version of this: in compliance mode a locked object "can't be overwritten or deleted by any user, including the root user", and the only way to remove it before the retention date is to delete the AWS account ([S3 Object Lock](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html)).

CISA adds a caution worth keeping: immutable storage "does not meet compliance criteria for certain regulations and misconfiguration can impose significant cost" ([#StopRansomware Guide](https://www.cisa.gov/stopransomware/ransomware-guide)). Our reading: immutability is the only one of the three that also protects you from your own account being stolen, and the only one that charges you for data you have changed your mind about. Set the retention period to something you would pay for.

The "0" is the part that turns a policy into a claim. It says the copies were read back and found complete, which is the subject of the last section.

## For one person with a laptop and a phone

The rule was written for an archive with a shelf of drives. On one laptop and one phone it translates like this.

| Layer                      | What it is                                                                                                                     | What it covers                                                                 | What it does not                                                                                     |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------- |
| The laptop's disk          | the working copy                                                                                                               | nothing on its own                                                             | everything, if it is the only copy                                                                   |
| An external drive at home  | Time Machine to a disk at least twice the Mac's size, encrypted ([Apple](https://support.apple.com/en-us/104984))              | drive failure, bad edits, an encryption you notice inside the retention window | fire, theft, flood, and anything that happens while the disk sits unplugged for months               |
| A second drive elsewhere   | Apple supports backing up to several disks and suggests keeping one at a second location                                       | the room being gone                                                            | a failure you do not notice before the disk is reused                                                |
| A cloud copy with versions | Backblaze personal backup, $99 a year per computer, one year of version history, restore by download or by mail on a USB drive | the machine being lost or stolen, and mistakes inside the version window       | deletion that syncs to every copy; anything older than the window                                    |
| The phone                  | iCloud Backup, or Google's phone backup                                                                                        | settings, messages and app data                                                | photos, once iCloud Photos is on: Apple lists photos among the things iCloud Backup does not include |

Three traps follow from those pages and from the deletion behaviour above.

1. **The phone's photos are usually in one place.** With iCloud Photos on, the originals live in iCloud and the phone holds a working set, and the iCloud backup leaves them out. Unless a Mac downloads the originals and is itself backed up, or you keep a separate export, there is one copy, not three.
2. **The Mac's library may be previews.** With Optimize Mac Storage, the Mac keeps smaller versions and the originals stay in iCloud. A backup of that Mac backs up the previews, and the only full copy is the one in iCloud.
3. **Deleting is instant everywhere.** Apple's and Google's photo services both propagate a deletion to every signed-in device. Versioning on the backup is what turns that from a catastrophe into an undo.

Our reading: on one person's machines, "2 media" is better read as two companies and two logins. A cloud copy held by the same account that holds the original is one copy with extra steps, and the test is whether an attacker with your password can delete both.

## What it costs

Every rate below was read from the provider's own page on 15 Dec 2026. The one-terabyte figures are arithmetic on those rates, done here.

| Where the copy lives      | Published rate                                                                                                                                     | 1 TB for a month         | Cost to get 1 TB back                             |
| ------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------ | ------------------------------------------------- |
| Backblaze B2              | $6.95 per TB per month ([pricing](https://www.backblaze.com/cloud-storage/pricing))                                                                | $6.95                    | free up to three times the stored data each month |
| Wasabi                    | $7.99 per TB per month, no egress or API charges ([pricing](https://wasabi.com/pricing))                                                           | $7.99                    | no egress charge                                  |
| Cloudflare R2             | $0.015 per GB per month, $0.0185 for new subscriptions from 1 Jan 2027 ([pricing](https://developers.cloudflare.com/r2/pricing/))                  | $15.00 now, $18.50 after | free egress                                       |
| Amazon S3                 | storage rate not checked (see Unverified); egress $0.09 per GB in AWS's worked example for Ireland ([pricing](https://aws.amazon.com/s3/pricing/)) | not priced here          | $90                                               |
| iCloud+ in Indonesia      | Rp 199,000 a month for 2 TB, Rp 59,000 for 200 GB ([plans](https://support.apple.com/en-us/108047))                                                | flat, not per TB         | included                                          |
| Google One                | $9.99 a month for 2 TB, $1.99 for 100 GB ([plans](https://one.google.com/about/plans))                                                             | flat, not per TB         | included                                          |
| Backblaze Computer Backup | $99 a year per computer, unlimited, one year of versions ([pricing](https://www.backblaze.com/cloud-backup/pricing))                               | $8.25 equivalent         | download, or a USB drive by mail                  |

Two things in that table matter more than the totals. The first is that the cheapest storage and the cheapest restore are not the same provider: the object stores with the lowest monthly rates are the ones that charge $90 to hand a terabyte back, while the ones with free egress charge more per month. The second is that the consumer plans are flat: Rp 199,000 a month for 2 TB costs the same whether you keep 40 GB or 1.9 TB, which makes them the cheapest option for most people and the least flexible.

Our reading: price the restore, not the storage. A backup you cannot afford to download is a backup you do not have, and the bill arrives on the worst day.

## How to tell that a backup restores

The rule counts copies. It does not say that any of them opens. CISA asks for backups to be tested "in a disaster recovery scenario" ([#StopRansomware Guide](https://www.cisa.gov/stopransomware/ransomware-guide)), and NIST's control catalogue has a separate item for it, [CP-9(1) Testing for Reliability and Integrity](https://csf.tools/reference/nist-sp-800-53/r5/cp/cp-9/), with a stronger one for restoring a sample of the data. Both are requirements about testing; the 3-2-1 rule has no such line, which is the gap the "0" in 3-2-1-1-0 was added to fill.

The public numbers on how often this goes wrong are about organisations, and they are not reassuring. [Veeam's 2026 report](https://www.veeam.com/company/press-release/veeam-report-reveals-a-market-wide-shift-from-recovery-confidence-to-proven-data-resilience-amid-ransomware-threats-and-ai-adoption.html) found that 90% of the security leaders it surveyed were confident they could recover, while only 28% of organisations hit by ransomware fully recovered all affected data, with an average of 72% recovered. In the Sophos survey, 57% of the attempts to compromise backups succeeded.

For one person, four checks in rising order of cost:

1. **Monthly, one file from each copy.** Pick a file at random, restore it to a different folder, and open it. This catches the commonest failure, a backup job that has been failing quietly.
2. **Monthly, one integrity check of the store.** With restic, `restic check` on its own does not verify that the pack files are unmodified; `--read-data` reads all of them, and `--read-data-subset=10%` checks a tenth, which is what makes a monthly check affordable ([restic docs](https://restic.readthedocs.io/en/stable/045_working_with_repos.html)). Other tools have an equivalent. The point is reading bytes back, not listing them.
3. **Quarterly, a folder onto another machine.** Restore a folder you actually use onto a different computer and work from it for a day. This is where missing permissions, missing keys and wrong paths show up.
4. **Yearly, the whole thing.** Restore the laptop to an empty disk and use it. Apple publishes [the instructions](https://support.apple.com/en-us/104984) for that restore; Backblaze offers restore by mail on a USB drive, which exists because downloading a terabyte over a home connection is not always practical.

Two habits make those checks real. Write the steps down somewhere that is not the machine being restored, and keep the backup password somewhere that is not the machine either. The restore is the only test that counts, and a backup nobody has read back is a hypothesis.

## The rule, restated

Three copies, two of them not in the same failure domain, one of them not reachable by the account that holds the original, and none of them unverified. That is 3-2-1-1-0 in the order that matters to one person, and it keeps the part of the original rule that was right: count your copies, and make sure one of them survives the room.

## Unverified

- **The book itself.** I did not read _The DAM Book_. The attribution rests on the US-CERT footnote to page 207 of the second edition and on Krogh's own account in the 2021 interview. Whether the wording in the 2005 first edition matches the 2009 second is not established here.
- **Amazon S3 storage rates.** The pricing page did not yield a per-gigabyte storage rate I could quote with confidence, so the table lists S3's egress rate only, and the $0.09 per GB comes from AWS's own worked example on that page.
- **Indonesian pricing for Google One.** The plans page I read showed US dollar prices. Google may bill Indonesian accounts in rupiah at different rates, and I did not check while signed in.
- **Restore speed.** No provider's actual restore throughput was measured. The table prices the transfer, not the wait.
- **External drives.** No current price for a multi-terabyte drive was checked, so there is no claim about the cheapest per-terabyte option.
- **The ransomware figures.** They are survey results about organisations with 100 to 5,000 employees, not a measurement of personal risk. They are the best public numbers found, not a prediction about any one person.
- **Immutability at Indonesian providers.** Whether any provider commonly used from Jakarta offers object lock or an equivalent was not checked.

## Sources

- Kingston Technology, [Metode Pencadangan Data 3-2-1](https://www.kingston.com/id/blog/data-security/321-data-backup-method), January 2025 (in Indonesian)
- Ruggiero and Heckathorn, [Data Backup Options](https://www.cisa.gov/sites/default/files/publications/data_backup_options.pdf), Carnegie Mellon for US-CERT, 2012
- The Backup Wrap-up, [Peter Krogh, who coined the 3-2-1 rule](https://www.backupwrapup.com/peter-krogh-who-coined-the-3-2-1-rule-on-our-podcast/), 22 Nov 2021
- Veeam, [3-2-1-1-0 in the Backup and Replication best practice guide](https://bp.veeam.com/vbr/1_Assessment/A_Infra_Overview/infra_overview.html) and [What is the 3-2-1 backup rule?](https://www.veeam.com/blog/321-backup-rule.html)
- CISA, [#StopRansomware Guide](https://www.cisa.gov/stopransomware/ransomware-guide)
- Sophos, [Ransomware payments increase 500% in the last year](https://www.sophos.com/en-us/press/press-releases/2024/04/ransomware-payments-increase-500-last-year-finds-sophos-state) and [The impact of compromised backups on ransomware outcomes](https://www.sophos.com/en-us/resources/impact-compromised-backups-ransomware-outcomes)
- Veeam, [Data Trust and Resilience Report 2026](https://www.veeam.com/company/press-release/veeam-report-reveals-a-market-wide-shift-from-recovery-confidence-to-proven-data-resilience-amid-ransomware-threats-and-ai-adoption.html)
- NIST SP 800-53, [CP-9 System Backup](https://csf.tools/reference/nist-sp-800-53/r5/cp/cp-9/)
- Apple, [Back up your Mac with Time Machine](https://support.apple.com/en-us/104984), [Back up to multiple disks](https://support.apple.com/guide/mac-help/use-time-machine-to-back-up-to-multiple-disks-mh40739/mac), [Backup methods for iPhone or iPad](https://support.apple.com/en-us/108771), [Set up and use iCloud Photos](https://support.apple.com/en-us/108782), [Optimize storage in Photos on Mac](https://support.apple.com/guide/photos/optimize-storage-in-photos-on-mac-phta9b4673b4/mac), [iCloud+ plans and pricing](https://support.apple.com/en-us/108047)
- Google, [Understand photo deletion in Google Photos](https://support.google.com/photos/community-guide/395262566/understand-photo-deletion-in-google-photos?hl=en), December 2025, and [Google One plans](https://one.google.com/about/plans)
- Backblaze, [B2 pricing](https://www.backblaze.com/cloud-storage/pricing) and [Computer Backup pricing](https://www.backblaze.com/cloud-backup/pricing)
- Wasabi, [Hot Cloud Storage pricing](https://wasabi.com/pricing)
- Cloudflare, [R2 pricing](https://developers.cloudflare.com/r2/pricing/)
- Amazon, [S3 pricing](https://aws.amazon.com/s3/pricing/) and [Locking objects with Object Lock](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html)
- restic, [Working with repositories: checking integrity](https://restic.readthedocs.io/en/stable/045_working_with_repos.html)
