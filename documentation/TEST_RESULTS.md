# Test Results

Tested on 2026-12-17 with Python in Windows PowerShell. No external packages were used.

| Test ID | Program | Test scenario | Expected output or behavior | Actual result | Status | Notes and observations |
|---|---|---|---|---|---|---|
| T1-A | task1_single_thread.py | Final program with join() | Numbers 1-5, then `Program completed.` | Numbers 1-5 appeared, followed by `Program completed.` | PASS | The join kept the main program waiting. |
| T1-B | Temporary no-join script | Remove join() | `Program completed.` may appear before the numbers | `Program completed.` appeared first, then numbers 1-5 | PASS | The temporary script was not retained. |
| T2-A | task2_multiple_threads.py | Run 1 with both joins | Both threads print 1-5 and `Both threads completed.` | Both threads printed 1-5; final message appeared | PASS | Interleaving differed from later runs. |
| T2-B | task2_multiple_threads.py | Run 2 with both joins | Both threads print 1-5 and finish | Both threads printed 1-5; final message appeared | PASS | Thread scheduling changed the output order. |
| T2-C | task2_multiple_threads.py | Run 3 with both joins | Both threads print 1-5 and finish | Both threads printed 1-5; final message appeared | PASS | Both joins completed successfully. |
| T3-A | task3_thread_synchronization.py | Final program with join() | Main continuation appears after download completion | Download completed first, then main continuation | PASS | The output was synchronized. |
| T3-B | Temporary no-join script | Remove join() | Main continuation may appear before download completion | Waiting and continuation appeared before download completion | PASS | The temporary script was not retained. |
| T4-A | task4_thread_lock.py | Final program with lock | `Final Counter: 200000` | `Final Counter: 200000` | PASS | Both threads incremented successfully. |
| T4-B | Temporary no-lock script | Five runs without lock protection | Result may vary; no incorrect result is not guaranteed | Five runs each produced `200000` | PASS | No race loss was observed in this CPython environment, but the result can vary. |
