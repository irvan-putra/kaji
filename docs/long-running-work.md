# Long-running work on a phone: progress, pause and a foreground service (a Bidik pattern)

Markdown copy of https://vanipy.com/kaji/long-running-work/ . Built with AI assistance (Instinct and others). Not everything has been reviewed by Irvan.

Kaji / Research · 30 Nov 2026Long-running work on a phone: progress, pause and a foreground service (a Bidik pattern)

Bidik trims a screen recording into a GIF or an MP4. On Irvan's Galaxy A24 the MP4 re-encode takes minutes, and that exposed three things any long job on a phone needs: it should say how far along it is, it should behave when the user leaves the app, and it should be allowed to keep running when that is what the user wants. This note is the pattern Bidik ended up with (versions 0.1.15 to 0.1.17), written so it can be reused. It is about the design, not the debugging history.

Proven vs not. Everything marked "tested" was run in CI, on an Android 14 emulator or in unit tests. None of it has been confirmed on the A24 yet. The reason the A24 app was being killed is a diagnosis from its log, not a proven cause (no logcat was available).

1. Progress that says something

Before this, the export dialog gave little sign of life, and on a slow phone that reads as frozen. The fix is a small tracker (ExportProgress) the export thread updates and the screen polls on a timer.

What it shows
Percent and a real progress bar
The pass: "pass 1 of 3: re-encoding video frames", then copying the sound (when the clip has audio), then writing the file
"frame 96 of 228"
Speed in frames per second
"about 1 min 06 s left"
Time elapsed, which keeps moving between frames
Design choices
Speed from a recent window. It is measured over the last 6 seconds, not the whole run, so a phone that slows down (heat, other apps) pulls the estimate with it instead of averaging in a fast start.
A stall lowers the estimate. The wait since the last frame counts against the speed, so a stuck job does not keep promising "10 seconds left".
The screen polls, the worker does not post. The worker only records numbers. A 400 ms timer reads them, so the clock and ETA keep moving and a fast job does not flood the UI thread.
Honest before data. Before the first frame it says "opening the recording" rather than a bare 0%.
Passes reset the counter. Each pass has its own frames and ETA; the ETA says "finishing this pass" at the end of one.

Tested: unit tests cover the ETA arithmetic, the windowed speed, the stall behavior and the pass reset, and a render test draws the block at phone width so truncation and bar placement can be looked at as a picture. A limit worth stating: the estimate is per pass and does not predict the passes after it, so a long final write step would not be in the ETA. On the test clips it is short.

2. Pause while the app is in the background

The A24 log (diagnostics file, 30 Nov) showed three process deaths in about 30 minutes. The two with a recorded reason were low_memory and excessive_resource_usage, both at importance 400. Android documents IMPORTANCE_CACHED (value 400) as a process holding cached code that is expendable, not running any app component the system cares about. Android also documents REASON_LOW_MEMORY as a kill by the low memory killer under memory pressure, and REASON_EXCESSIVE_RESOURCE_USAGE as a kill for excessive resource use.

In the last two sessions the log shows no export starting at all, only a loop search that had begun. The working diagnosis: heavy full-resolution decoding kept running after the user switched to another app, and Android killed the cached process for it. That is consistent with the log and with the timing of his messages, but it is not proven. Version 0.1.16 acted on it:

One gate (ForegroundGate) sits in front of every frame decode. When the app is not on screen, the decode worker waits instead of decoding, and carries on when the app returns.
The app costs no CPU while paused. Tested on the emulator: with the app marked backgrounded mid-export, the process used 8 ms of CPU over 4 seconds, frames stayed at 8, and after returning the export finished. (CI artifact pause-cpu.txt.)
Because the decoder is a single shared worker, one check covers exports, GIFs and the loop search.

What "pause" is not: it is not saved state. The job holds its codec and position in memory and simply waits. If the process is killed while paused, the export is lost and has to be started again. For MP4 exports the app writes a small marker file while the export runs and, on the next launch, logs that it was interrupted, plus Android's recorded reason for the previous exit (getHistoricalProcessExitReasons, API 30 and later). That reason logging is what made the diagnosis above possible, and it is worth adding before the first long job ships, because a killed process cannot log anything itself.

3. A foreground service when the user wants the job to continue

Pausing is a safe default, but it makes the user watch the screen. Irvan chose a foreground service instead (his words, 30 Nov: "i want foreground service"), shipped in 0.1.17.

Type. dataSync with the FOREGROUND_SERVICE_DATA_SYNC permission. Android's service-types page lists "import or export operations" and "local file processing" among its descriptions. The permission had been removed from Bidik in 0.1.12 and is re-added on purpose; the release gate's permission baseline records the change and the reason.
What the service does. Almost nothing: it holds the process foreground and shows a notification with percent, pass, frame count and time left, updated once a second from the same progress tracker. The export itself still runs in the app's own coroutine.
One switch. While the service is active the gate lets decoding continue in the background. If the service fails to start, the gate falls back to pausing (the failure is logged), so the worse case is the 0.1.16 behavior. The loop search is not an export and still pauses in the background.
Lifecycle. It starts with the export panel and stops when the export ends, fails or is cancelled.

Tested on the emulator: the export started under the service, the app was sent to the background (gate off, Home pressed), and dumpsys activity services reported isForeground=true with types=00000001 (data sync). The export kept going and finished, 45 frames written while backgrounded and 90 in total.

Limits found. The notification only shows if the user has granted the notification permission; on the emulator it was not granted and was not posted, while the foreground state did not depend on it. Swiping the app away from recents destroys the activity and cancels the export, because the work lives in the activity's scope. A foreground service lowers the chance of being killed under memory pressure; it does not remove it. We did not check the newer Android limits on how long a data-sync service may run.

The pattern, in short

Need | Mechanism | Cost | 
Say how far along it is | Tracker with passes, frames, recent-window speed and ETA, polled by a timer | Estimate covers the current pass only | 
Do not get killed when backgrounded | Gate heavy work on app visibility; wait, do not spin | Work stops until the user returns; a kill while paused loses it | 
Keep running in the background | Foreground service of the right type plus a notification | A new permission, a visible notification, and still not kill-proof | 
Know why it died | Running-marker file plus exit-reason logging on next start | Tells you afterwards; it cannot prevent anything | 

The device it was tuned on

Samsung Galaxy A24 with 4 GB of RAM (as Irvan described it; not re-checked against a spec sheet). The exact-frame re-encode decodes each frame by seeking, at full screen resolution, and ran at roughly one frame per second on the phone. That is an estimate from his logs and screenshots, not a benchmark. A faster sequential decoder has not been tried on the phone. Progress, pause and the service make the slow path tolerable; they do not make it fast.

Sources and scope

ApplicationExitInfo (Android Developers): REASON_LOW_MEMORY, REASON_EXCESSIVE_RESOURCE_USAGE
RunningAppProcessInfo (Android Developers): IMPORTANCE_CACHED, constant value 400
Foreground service types (Android Developers): the data sync type and its permission
Bidik releases 0.1.15, 0.1.16 and 0.1.17, and the CI runs behind the tests named above (in the Bidik repo, under Actions)
The A24 diagnostics log, shared by Irvan on 30 Nov 2026 (not published; excerpts are described, not quoted)

Checked 30 November 2026. The Android claims are from the pages above as fetched that day. The cause of the A24 kills is a diagnosis, not a finding.

