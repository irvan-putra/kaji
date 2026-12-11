# Flash drive or portable SSD: what to carry

Page: <https://vanipy.com/kaji/flash-drive-vs-portable-ssd/>

Asked by Irvan in the app on 11 Dec 2026: which is better and safer, a flash drive or a portable SSD, for carrying data. The page answers it for his situation, a software engineer in Jakarta deciding what to put in a bag and on a keychain.

This note records what the page checked and what it concludes. Nothing was bought, opened or benchmarked.

## What the page says

- For work files, a 1 TB portable SSD on USB 3.2 Gen 2 is the better and safer choice. The gap that matters is not the peak number on the box but sustained writes and small files: a tested SanDisk Extreme Fit 512 GB stick measured 383 MB/s read, 171 MB/s write and 9.3/3.2 MB/s at 4K random, against 1,750 MB/s and above for portable SSDs before their cache empties.
- For handing files to people and living on a keychain, a 128 to 256 GB flash drive from a known brand is fine and costs about half as much per gigabyte. Nothing irreplaceable should live only on it.
- Neither is a backup and neither is cold storage. Both are NAND, both fail suddenly, and the often quoted "1 year at 30 °C" retention figure is a JEDEC floor for a fully worn drive, not a shelf life.
- Encryption should be software (BitLocker To Go, VeraCrypt, LUKS). The drives' own hardware encryption has a documented record of flaws, including Samsung's T3 and T5 in CERT's advisory.
- The counterfeit market is the strongest single argument against sticks: fake capacity firmware that overwrites what you already stored, and listings that put a "1 TB" stick at a few hundred thousand rupiah next to genuine 1 TB drives at Rp3.4 million to Rp5.5 million.
- Price per terabyte flips with capacity. At 256 GB the stick wins at about Rp1.75 to 2.1 million per TB. At 1 TB a portable SSD at Rp3.2 million is cheaper per TB than a 1 TB flash drive at Rp4.2 to 5.5 million, and several times faster.

## What was checked, and how

- Standards and vendor documents for retention and hardware encryption: JEDEC JESD218 (client class, 1 year at 30 °C powered off at rated endurance), Kalstor's reading of the JEDEC temperature curve (about 52 weeks at 30 °C, 404 weeks at 25 °C, 8 weeks at 55 °C), CERT VU#395981, Microsoft's BitLocker page, VeraCrypt's documentation, Samsung's T7 data sheet (which publishes no TBW).
- Published measurements, not our own: SSD-Tester's SanDisk Extreme Fit 512 GB test, Eyes on Flash's summary of Tom's Hardware's 15 and 30 minute sustained-write runs and bridge-chip behaviour, StorageReview on thermal throttling, PCWorld's Teamgroup X2 Max test (NVMe internals in a stick).
- Failure reports: Ars Technica on CBL's study of failed sticks (scrubbed NAND, microSD soldered to a USB board) and on the 2023 SanDisk Extreme failures, Tom's Hardware on Attingo's hardware explanation, and Google's FAST 2016 field study (uncorrectable errors on 2 to 6 of every 1,000 drive days).
- Power-loss behaviour from Tseng, Grupp and Swanson, DAC 2011: an interrupted write can corrupt data written earlier, and translation-layer corruption can make the whole drive unreadable.
- Prices from Tokopedia search pages on 11 Dec 2026: 256 GB flash, 1 TB flash, 1 TB portable SSD. Listing prices only, official brand stores where one existed.

## Not checked

- No drive was bought, opened or benchmarked.
- No warranty or service check for any brand in Indonesia.
- No endurance rating exists for any model named, so the page does not rank two specific models on wear.
- Whether a specific enclosure passes TRIM on a specific OS was not tested.
- The retention curve is JEDEC's model as a vendor summarises it, not a measurement of a drive sold in Jakarta.

## Sources

- Wikipedia, USB flash drive (retention, wear leveling, connector cycles, counterfeit firmware, sudden failure)
- JEDEC, JESD218, Solid-State Drive Requirements and Endurance Test Method
- Kalstor, Flash data retention: heat, wear and power-off storage, 23 Jun 2026
- Tseng, Grupp and Swanson, Understanding the Impact of Power Loss on Flash Memory, DAC 2011
- Schroeder et al., Flash Reliability in Production, FAST 2016
- Ars Technica, Those free USB sticks in your drawer are somehow crappier than you thought, 7 Feb 2024 (CBL Data Recovery study)
- Ars Technica, SanDisk Extreme SSDs keep abruptly failing, 19 May 2023
- Tom's Hardware, SanDisk Extreme Pro failures result from design and manufacturing flaws, says data recovery firm, 12 Nov 2023
- Eyes on Flash, Portable SSDs and enclosures (bridge chips, sustained writes, thermal throttling)
- StorageReview, The best portable SSD for sustained performance
- SSD-Tester, SanDisk Extreme Fit 512 GB test
- PCWorld, Teamgroup X2 Max review
- GRC, ValiDrive FAQ
- heise Download, h2testw
- CERT/CC, VU#395981, self-encrypting hard drives do not adequately protect data
- Microsoft Learn, BitLocker device encryption (BitLocker To Go)
- VeraCrypt, documentation
- Samsung, Portable SSD T7 data sheet, 2025
- Tokopedia, flashdisk 256 GB, flashdisk 1 TB and SSD portable 1 TB search pages, read 11 Dec 2026
